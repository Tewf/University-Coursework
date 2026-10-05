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
    writeTour(Tour{{0, 2, 4, 1, 3}}, path.string(), "example.tour");
    EXPECT_EQ(contentsOf(path), "NAME : example.tour\n"
                                "TYPE : TOUR\n"
                                "DIMENSION : 5\n"
                                "TOUR_SECTION\n"
                                "1\n3\n5\n2\n4\n"
                                "-1\n"
                                "EOF\n");
    std::filesystem::remove(path);
}

TEST(TourWriter, RefusesAnUnwritablePath) {
    EXPECT_THROW(writeTour(Tour{{0}}, "/nonexistent-directory/x.tour", "x"), std::runtime_error);
}
