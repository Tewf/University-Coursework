# C++20, warnings as errors, no dependency outside the standard library.
CXX      = g++
CXXFLAGS = -std=c++20 -Wall -Wextra -Wpedantic -Werror -O2

LIB_SOURCES = maze.cpp region_tree.cpp generator.cpp invariants.cpp solver.cpp svg.cpp
LIB_OBJECTS = $(LIB_SOURCES:.cpp=.o)
PROGRAMS    = maze benchmark tests

.PHONY: all test clean

all: $(PROGRAMS)

maze: main.o $(LIB_OBJECTS)
	$(CXX) $^ -o $@

benchmark: benchmark.o $(LIB_OBJECTS)
	$(CXX) $^ -o $@

tests: tests.o $(LIB_OBJECTS)
	$(CXX) $^ -o $@

%.o: %.cpp $(wildcard *.hpp)
	$(CXX) $(CXXFLAGS) -c $< -o $@

test: tests
	./tests

clean:
	rm -f *.o $(PROGRAMS) maze.svg
