// the functions that given any txt file will return, a lower triangular distance matrix
// the distance matrix is a square matrix where the element at row i and column j represents the
// distance between node(city) i and node(city) j

#include <fstream>
#include <iostream>
#include <vector>

std::vector<std::vector<float>> getLowerTriangularMatrix(std::string file);

std::vector<std::vector<float>> getNodes(std::string &fileStream);

std::vector<std::vector<float>> getLowerTriangularMatrix(std::vector<std::vector<float>> nodes);

float euclideanDistance(float x1, float y1, float x2, float y2);
