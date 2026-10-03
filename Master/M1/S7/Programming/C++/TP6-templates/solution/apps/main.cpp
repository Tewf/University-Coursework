// Runs every question of TP6 once, in order, printing what each returns.

#include <iostream>
#include <string>
#include <vector>

#include "arithmetic.hpp"
#include "map.hpp"
#include "matrix.hpp"
#include "maximum.hpp"
#include "pair.hpp"
#include "print.hpp"
#include "vector.hpp"

int square(int x) {
    return x * x;
}

double halve(double x) {
    return x / 2.0;
}

int main() {
    std::cout << "Q1 max\n";
    std::cout << "  int:    " << generic::max(3, 7) << '\n';
    std::cout << "  float:  " << generic::max(2.5f, -1.0f) << '\n';
    std::cout << "  char:   " << generic::max('a', 'z') << '\n';
    std::cout << "  string: " << generic::max(std::string("pear"), std::string("apple")) << '\n';

    std::cout << "Q2 add\n";
    std::cout << "  int:    " << generic::add(2, 3) << '\n';
    std::cout << "  double: " << generic::add(0.1, 0.2) << '\n';
    std::cout << "  string: " << generic::add(std::string("tem"), std::string("plate")) << '\n';

    std::cout << "Q3 add on std::vector<int>\n  ";
    std::vector<int> summed = generic::add(std::vector<int>{1, 2, 3}, std::vector<int>{10, 20, 30});
    generic::print_to(std::cout, summed[0], summed[1], summed[2]);

    std::cout << "Q4 average\n";
    std::cout << "  {1, 2}:          " << generic::average(std::vector<int>{1, 2}) << '\n';
    std::cout << "  {1.5, 2.5, 3.5}: " << generic::average(std::vector<double>{1.5, 2.5, 3.5}) << '\n';

    std::cout << "Q5 map\n  ";
    std::vector<int> numbers = {1, 2, 3, 4};
    std::vector<int> squares = generic::map(square, numbers);
    generic::print_to(std::cout, squares[0], squares[1], squares[2], squares[3]);
    std::cout << "  original still ";
    generic::print_to(std::cout, numbers[0], numbers[1], numbers[2], numbers[3]);
    std::cout << "  halves of {3, 5}: ";
    std::vector<double> halves = generic::map(halve, std::vector<double>{3.0, 5.0});
    generic::print_to(std::cout, halves[0], halves[1]);

    std::cout << "Q6 Pair\n";
    generic::Pair<std::string, int> age("Ada", 36);
    std::cout << "  " << age.first() << " is " << age.second() << '\n';

    std::cout << "Q7 Vector<T>\n";
    generic::Vector<std::string> words;
    words.push_back("generic");
    words.push_back("vector");
    words.insert(0, "a");
    std::cout << "  size " << words.size() << ": " << words[0] << ' ' << words[1] << ' ' << words[2]
              << '\n';
    generic::Vector<double> zeros(3);
    std::cout << "  Vector<double>(3) holds " << zeros[0] << ' ' << zeros[1] << ' ' << zeros[2]
              << '\n';

    std::cout << "Q8 Matrix\n";
    generic::Matrix<2, 3> a;
    generic::Matrix<3, 2> b;
    for (size_t row = 0; row < 2; row++) {
        for (size_t col = 0; col < 3; col++) {
            a.set(row, col, static_cast<float>(row * 3 + col + 1));
            b.set(col, row, static_cast<float>(row * 3 + col + 1));
        }
    }
    std::cout << "a (2x3) =\n" << a;
    std::cout << "a + a * 0.5 =\n" << (a + a * 0.5f);
    std::cout << "a * b (2x2) =\n" << (a * b);

    std::cout << "Q9 variadic max\n";
    std::cout << "  max_int(4, 9, 2, 7):       " << generic::max_int(4, 9, 2, 7) << '\n';
    std::cout << "  max(1.5, 0.2, 8.25, 3.0): " << generic::max(1.5, 0.2, 8.25, 3.0) << '\n';
    std::cout << "  max('q', 'b', 'x'):        " << generic::max('q', 'b', 'x') << '\n';

    std::cout << "Q10 variadic print\n  ";
    generic::print_ints_to(std::cout, 1, 2, 3);
    std::cout << "  ";
    generic::print("mixed:", 42, 3.5, 'c', std::string("and a string"));
    return 0;
}
