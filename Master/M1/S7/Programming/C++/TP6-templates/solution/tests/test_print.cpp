#include <gtest/gtest.h>

#include <sstream>
#include <string>

#include "print.hpp"

TEST(PrintInts, SeparatesBySpacesAndEndsTheLine) {
    std::ostringstream out;
    generic::print_ints_to(out, 1, 2, 3);
    EXPECT_EQ(out.str(), "1 2 3\n");
}

TEST(Print, AcceptsMixedTypes) {
    std::ostringstream out;
    generic::print_to(out, "x =", 42, 3.5, 'c', std::string("end"));
    EXPECT_EQ(out.str(), "x = 42 3.5 c end\n");
}

TEST(Print, NoArgumentIsAnEmptyLine) {
    std::ostringstream out;
    generic::print_to(out);
    EXPECT_EQ(out.str(), "\n");
}
