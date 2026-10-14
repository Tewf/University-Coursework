// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05; missing folders with Claude Opus 5.5 on 2026-10-13.

#include <gtest/gtest.h>

#include "InstanceReaderWriter/TourWriter.h"

#include <filesystem>
#include <fstream>
#include <sstream>

namespace {

std::string contentsOf(const std::filesystem::path& path) {
    std::ifstream file(path);
    std::stringstream contents;
    contents << file.rdbuf();
    return contents.str();
}

} // namespace

TEST(TourWriter, WritesTheSubjectsExample) {
    const std::filesystem::path path = std::filesystem::temp_directory_path() / "example.tour";
    writeTour(Tour({0, 2, 4, 1, 3}), path.string(), "example.tour");
    EXPECT_EQ(contentsOf(path), "NAME : example.tour\n"
                                "TYPE : TOUR\n"
                                "DIMENSION : 5\n"
                                "TOUR_SECTION\n"
                                "1\n3\n5\n2\n4\n"
                                "-1\n"
                                "EOF\n");
    std::filesystem::remove(path);
}

TEST(TourWriter, CreatesTheFoldersOnTheWay) {
    const std::filesystem::path folder = std::filesystem::temp_directory_path() / "tour-writer-test";
    std::filesystem::remove_all(folder);
    const std::filesystem::path path = folder / "out" / "x.tour";
    writeTour(Tour({0}), path.string(), "x.tour");
    EXPECT_TRUE(std::filesystem::exists(path));
    std::filesystem::remove_all(folder);
}

TEST(TourWriter, RefusesAnUnwritablePath) {
    EXPECT_THROW(writeTour(Tour({0}), "/nonexistent-directory/x.tour", "x"), std::runtime_error);
}
