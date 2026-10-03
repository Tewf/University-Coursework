// Runs the four file functions on one file:
//   file-tools <file> <word> [text-to-append]
// prints the file, counts its lines and words, says whether <word> is in it and, when a
// third argument is given, appends it followed by '\n' and counts again.
// Any file error is caught here, printed on std::cerr, and the program exits with EXIT_FAILURE.
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include "file_tools.hpp"

int main(int argc, char *argv[]) {
    if (argc != 3 && argc != 4) {
        std::cerr << "Usage: " << argv[0] << " <file> <word> [text-to-append]" << std::endl;
        return EXIT_FAILURE;
    }
    std::string file_name = argv[1];
    std::string word = argv[2];

    try {
        print_file(file_name, std::cout);
        LineAndWordCount count = count_lines_and_words(file_name);
        std::cout << count.lines << " lines, " << count.words << " words" << std::endl;
        if (contains_word(file_name, word)) {
            std::cout << "\"" << word << "\" is in the file" << std::endl;
        } else {
            std::cout << "\"" << word << "\" is not in the file" << std::endl;
        }
        if (argc == 4) {
            append_to_file(file_name, std::string(argv[3]) + "\n");
            count = count_lines_and_words(file_name);
            std::cout << "after appending: " << count.lines << " lines, " << count.words
                      << " words" << std::endl;
        }
    } catch (const std::runtime_error &e) {
        std::cerr << "Error: " << e.what() << std::endl;
        return EXIT_FAILURE;
    }
    return EXIT_SUCCESS;
}
