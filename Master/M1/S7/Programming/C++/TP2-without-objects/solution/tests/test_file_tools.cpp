#include <gtest/gtest.h>

#include <filesystem>  // temp_directory_path, remove: C++17
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <string>

#include "file_tools.hpp"

// A file in the system's temporary folder, written with `content` and removed by the test.
static std::string make_file(const std::string &name, const std::string &content) {
    std::string path = (std::filesystem::temp_directory_path() / name).string();
    std::ofstream file(path);
    file << content;
    return path;
}

TEST(FileTools, PrintFileCopiesEveryLine) {
    std::string path = make_file("tp2-print.txt", "first line\n\nthird line");
    std::ostringstream out;
    print_file(path, out);
    EXPECT_EQ(out.str(), "first line\n\nthird line\n");
    std::filesystem::remove(path);
}

TEST(FileTools, AppendAddsTextAtTheEnd) {
    std::string path = make_file("tp2-append.txt", "one\n");
    append_to_file(path, "two\n");
    append_to_file(path, "three");
    std::ostringstream out;
    print_file(path, out);
    EXPECT_EQ(out.str(), "one\ntwo\nthree\n");
    std::filesystem::remove(path);
}

TEST(FileTools, AppendCreatesAMissingFile) {
    std::string path = (std::filesystem::temp_directory_path() / "tp2-created.txt").string();
    std::filesystem::remove(path);
    append_to_file(path, "new\n");
    EXPECT_EQ(count_lines_and_words(path).lines, 1u);
    std::filesystem::remove(path);
}

TEST(FileTools, CountsLinesAndWords) {
    std::string path = make_file("tp2-count.txt", "The cat sat.\n  two   words \n\nlast line no newline");
    LineAndWordCount count = count_lines_and_words(path);
    EXPECT_EQ(count.lines, 4u);
    EXPECT_EQ(count.words, 9u);
    std::filesystem::remove(path);
}

TEST(FileTools, EmptyFileHasNoLines) {
    std::string path = make_file("tp2-empty.txt", "");
    LineAndWordCount count = count_lines_and_words(path);
    EXPECT_EQ(count.lines, 0u);
    EXPECT_EQ(count.words, 0u);
    std::filesystem::remove(path);
}

TEST(FileTools, FindsWholeWordsOnly) {
    std::string path = make_file("tp2-word.txt", "the cats sat\non the mat.\n");
    EXPECT_TRUE(contains_word(path, "sat"));
    EXPECT_TRUE(contains_word(path, "on"));
    EXPECT_FALSE(contains_word(path, "cat"));  // only "cats" is there
    EXPECT_FALSE(contains_word(path, "mat"));  // only "mat." is there
    std::filesystem::remove(path);
}

TEST(FileTools, MissingFileThrows) {
    std::string path = (std::filesystem::temp_directory_path() / "tp2-no-such-file.txt").string();
    std::filesystem::remove(path);
    std::ostringstream out;
    EXPECT_THROW(print_file(path, out), std::runtime_error);
    EXPECT_THROW(count_lines_and_words(path), std::runtime_error);
    EXPECT_THROW(contains_word(path, "x"), std::runtime_error);
}

TEST(FileTools, DirectoryThrows) {
    // A directory opens like a file on Linux; the first read is what fails
    std::string path = std::filesystem::temp_directory_path().string();
    std::ostringstream out;
    EXPECT_THROW(print_file(path, out), std::runtime_error);
    EXPECT_THROW(count_lines_and_words(path), std::runtime_error);
    EXPECT_THROW(contains_word(path, "x"), std::runtime_error);
    EXPECT_THROW(append_to_file(path, "x"), std::runtime_error);
}
