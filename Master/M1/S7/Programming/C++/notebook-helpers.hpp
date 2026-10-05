// What every explained notebook of the C++ TPs needs and the C++20 kernel
// (xeus-cpp) does not give by itself. Each notebook starts with
//
//     #include "../../notebook-helpers.hpp"
//     Cpp::AddIncludePath("../solution/include");   // in its own cell, before any #include
//
// and then shows the code of ../solution/ with show(), includes its headers and
// sources to call them, and runs the built programs with run().
//
// What the kernel settles, found by trial on xeus-cpp 0.10:
// - the value of a trailing expression (a cell ending in `x`) is not shown, so
//   every result goes through std::cout;
// - Cpp::AddIncludePath takes effect only for the cells after the one that
//   calls it, so it gets a cell of its own;
// - a variable defined in a cell is a global: a lambda uses it directly and
//   must not capture it;
// - a cell meant to fail (a call the compiler must refuse) stays simple: a
//   cell that fails after instantiating new templates leaves them
//   half-emitted, and every later cell that needs them fails too.
#pragma once

#include <cstdio>
#include <fstream>
#include <iostream>
#include <string>
#include <sys/wait.h>
#include <vector>

#include "CppInterOp/CppInterOp.h"
#include "xcpp/xdisplay.hpp"

// A piece of source, displayed by Jupyter as a highlighted code block.
struct Source {
    std::string language;  // the fence's language: cpp, cmake, python
    std::string text;
};

nl::json mime_bundle_repr(const Source& source) {
    nl::json bundle = nl::json::object();
    bundle["text/markdown"] = "```" + source.language + "\n" + source.text + "```\n";
    bundle["text/plain"] = source.text;
    return bundle;
}

// The highlighting language for a file, from its name: C++ unless it is a
// CMake or a Python file.
std::string language_of(const std::string& path) {
    if (path.ends_with(".cmake") || path.ends_with("CMakeLists.txt")) {
        return "cmake";
    }
    if (path.ends_with(".py")) {
        return "python";
    }
    return "cpp";
}

// The number of leading spaces of a line.
size_t indentation(const std::string& line) {
    return line.find_first_not_of(' ');
}

// Display a file of ../solution/, or only the lines of it from the first one
// containing `first` to the one containing `last` (to the end of the file
// when `last` is empty or never found). `last` is looked for from the line
// after the first one, so a comment holding a brace does not end the display
// it opens; show(path, marker, marker) shows that one line. Among the lines
// containing `last`, the first one indented no deeper than the `first` line
// wins, so show("x.cpp", "int f(", "}") ends at f's own closing brace and not
// at the brace of an `if` inside it; when no such line exists, the first one
// containing `last` is taken, so a marker inside the block works too. The
// notebook never holds a copy of the code: this reads it from the solution
// as it is.
void show(const std::string& path, const std::string& first = "", const std::string& last = "") {
    std::ifstream file("../solution/" + path);
    if (!file) {
        std::cout << "no such file in ../solution/: " << path << std::endl;
        return;
    }
    std::vector<std::string> lines;
    std::string line;
    bool inside = first.empty();
    size_t start_indentation = 0;
    size_t end_at_same_depth = std::string::npos;  // index of the line to stop at, if found
    size_t end_anywhere = std::string::npos;
    while (std::getline(file, line)) {
        if (!inside && line.find(first) != std::string::npos) {
            inside = true;
            start_indentation = indentation(line);
        }
        if (!inside) {
            continue;
        }
        lines.push_back(line);
        if (lines.size() == 1 && last == first) {
            end_at_same_depth = 0;  // the one line asked for
            break;
        }
        bool holds_last = !last.empty() && line.find(last) != std::string::npos && lines.size() > 1;
        if (holds_last && end_anywhere == std::string::npos) {
            end_anywhere = lines.size() - 1;
        }
        if (holds_last && indentation(line) <= start_indentation) {
            end_at_same_depth = lines.size() - 1;
            break;
        }
    }
    size_t end = end_at_same_depth != std::string::npos ? end_at_same_depth
                 : end_anywhere != std::string::npos    ? end_anywhere
                                                        : lines.size() - 1;
    std::string selected;
    for (size_t i = 0; i < lines.size() && i <= end; i++) {
        selected += lines[i] + "\n";
    }
    xcpp::display(Source{language_of(path), selected});
}

// Declared below; load_solution_library() runs the build through it.
void run(const std::string& command);

// Compile ../solution/src/*.cpp into one shared library and load it into the
// kernel, so the cells can #include the headers of ../solution/include/ and
// call the real code. Prints "library loaded", or the compiler's errors.
//
// A small unit without virtual methods can also be loaded by including its
// source, `#include "../solution/src/x.cpp"`. A class with virtual methods
// cannot: the kernel re-emits its vtable and typeinfo in every cell that uses
// the class and stops on "duplicate definition of symbol _ZTV...". With the
// definitions in a library, the cells only refer to them.
void load_solution_library() {
    run("mkdir -p ../solution/build/notebook && g++ -std=c++20 -g -fPIC -shared"
        " -I../solution/include ../solution/src/*.cpp -o ../solution/build/notebook/libsolution.so");
    bool loaded = Cpp::LoadLibrary("../solution/build/notebook/libsolution.so", false);
    std::cout << (loaded ? "library loaded" : "the library could not be loaded") << std::endl;
}

// Run a shell command and print what it writes, standard error included, as
// the "!" magic does in a Python notebook. A non-zero exit status is printed
// on its own line, so a failing build or test is visible in the output. The
// command runs in a subshell, so the redirection covers every part of a
// pipeline or a "; echo $?", not only its last command; the newline before
// the closing parenthesis keeps a trailing "# comment" from swallowing it.
void run(const std::string& command) {
    FILE* pipe = popen(("( " + command + "\n) 2>&1").c_str(), "r");
    char buffer[4096];
    while (fgets(buffer, sizeof buffer, pipe) != nullptr) {
        std::cout << buffer;
    }
    int status = pclose(pipe);
    if (status != 0) {
        std::cout << "[exit status " << WEXITSTATUS(status) << "]" << std::endl;
    }
}
