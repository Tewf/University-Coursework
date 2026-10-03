#include "file_tools.hpp"

#include <fstream>
#include <sstream>
#include <stdexcept>

// Q10 to Q13 first printed their errors on std::cerr and returned 0 or false; Q14 turned
// each of those prints into a throw, so a caller can tell "no word found" from "no file".

void print_file(const std::string &file_name, std::ostream &out) {
    std::ifstream file(file_name);
    if (!file.is_open()) {
        throw std::runtime_error("cannot open " + file_name + " for reading");
    }
    std::string line;
    while (std::getline(file, line)) {
        out << line << '\n';
    }
    // A directory opens without error on Linux; the read is what fails, and sets badbit.
    if (file.bad()) {
        throw std::runtime_error("cannot read " + file_name);
    }
}

void append_to_file(const std::string &file_name, const std::string &text) {
    std::ofstream file(file_name, std::ios::app);
    if (!file.is_open()) {
        throw std::runtime_error("cannot open " + file_name + " for writing");
    }
    file << text;
    if (!file) {
        throw std::runtime_error("cannot write to " + file_name);
    }
}

LineAndWordCount count_lines_and_words(const std::string &file_name) {
    std::ifstream file(file_name);
    if (!file.is_open()) {
        throw std::runtime_error("cannot open " + file_name + " for reading");
    }
    LineAndWordCount count;
    count.lines = 0;
    count.words = 0;
    std::string line;
    while (std::getline(file, line)) {
        count.lines++;
        std::istringstream line_stream(line);
        std::string word;
        while (line_stream >> word) {
            count.words++;
        }
    }
    if (file.bad()) {
        throw std::runtime_error("cannot read " + file_name);
    }
    return count;
}

bool contains_word(const std::string &file_name, const std::string &word) {
    std::ifstream file(file_name);
    if (!file.is_open()) {
        throw std::runtime_error("cannot open " + file_name + " for reading");
    }
    std::string current;
    while (file >> current) {
        if (current == word) {
            return true;
        }
    }
    if (file.bad()) {
        throw std::runtime_error("cannot read " + file_name);
    }
    return false;
}
