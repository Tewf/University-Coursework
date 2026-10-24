// The TOUR file: the subject's example byte for byte, folders made, bad paths refused;
// and where TSPsolver writes it: a file path kept, a folder given <instance>-<method>.tour.
// Generated with Claude Code (Anthropic) on 2026-10-05, 2026-10-13 and 2026-10-24. DALIA D3, see the report.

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

TEST(TourPath, KeepsAFilePathAsTheSubjectAsks) {
    EXPECT_EQ(tourPath("out/x.tour", "instances/berlin52.tsp", "trivial"), "out/x.tour");
}

TEST(TourPath, NamesTheTourAfterInstanceAndMethodInAFolder) {
    EXPECT_EQ(tourPath("out/", "instances/berlin52.tsp", "trivial"), "out/berlin52-trivial.tour");
}

TEST(TourPath, TreatsAnExistingFolderAsAFolder) {
    const std::filesystem::path folder = std::filesystem::temp_directory_path() / "tour-path-test";
    std::filesystem::create_directories(folder);
    EXPECT_EQ(tourPath(folder.string(), "burma14.tsp", "held-karp"), (folder / "burma14-held-karp.tour").string());
    std::filesystem::remove_all(folder);
}
