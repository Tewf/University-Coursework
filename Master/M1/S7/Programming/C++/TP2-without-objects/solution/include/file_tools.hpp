#pragma once

#include <cstddef>
#include <iostream>
#include <string>

// File functions of the practical's second part (Q10 to Q14). Every error is reported by
// throwing std::runtime_error, whose what() names the file; nothing is printed on std::cerr.

// How many lines and words a file holds (Q12).
struct LineAndWordCount {
    std::size_t lines;
    std::size_t words;
};

// Writes the content of the file `file_name` to `out`, line by line, each followed by '\n' (Q10).
// Throws std::runtime_error when the file cannot be opened or read (missing, no permission,
// a directory); lines already written to `out` before a read error stay written.
void print_file(const std::string &file_name, std::ostream &out);

// Adds `text` at the end of the file `file_name`, exactly as given: no newline is added (Q11).
// The file is created when it does not exist.
// Throws std::runtime_error when the file cannot be opened or written.
void append_to_file(const std::string &file_name, const std::string &text);

// Counts the lines and the words of the file `file_name` (Q12). A word is a run of
// characters without whitespace; a last line without '\n' still counts as a line.
// Throws std::runtime_error when the file cannot be opened or read.
LineAndWordCount count_lines_and_words(const std::string &file_name);

// True when `word` appears in the file `file_name` as a whole word, a run of characters
// between whitespace (Q13): "cat" is not found in "cats" nor in "cat,".
// Throws std::runtime_error when the file cannot be opened or read.
bool contains_word(const std::string &file_name, const std::string &word);
