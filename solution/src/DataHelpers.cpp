// the functions that given any txt file will return, a lower triangular distance matrix
// the distance matrix is a square matrix where the element at row i and column j represents the
// distance between node(city) i and node(city) j
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

std::vector<std::vector<float>> getLowerTriangularMatrix(string filename) {
    string cline;
    string text;
    int dimension;
    // Read from the text file
    ifstream MyReadFile(filename);

    // Use a while loop together with the getline() function to read the file line by line
    while (getline(MyReadFile, cline)) {
        if (cline.find("DIMENSION") != string::npos) {
            dimension = stoi(cline.substr(cline.find(":") + 1));
        }
        // Output the text from the file
        bool isFound = cline.find("EDGE_WEIGHT_SECTION") != string::npos;
        if (isFound) {
            break;
        }
    };
    while (getline(MyReadFile, cline)) {
        bool isFound = cline.find("DISPLAY_DATA_SECTION") != string::npos;
        if (isFound) {
            break;
        }
        text += cline + " ";
    };
    MyReadFile.close();

    string space_delimiter = " ";
    vector<string> words{};

    size_t pos = 0;
    while ((pos = text.find(space_delimiter)) != string::npos) {
        words.push_back(text.substr(0, pos));
        text.erase(0, pos + space_delimiter.length());
    }
    std::vector<std::vector<float>> matrix(dimension, std::vector<float>(dimension, 0));
    for (int i = 0; i < dimension; i++) {
        for (int j = 0; j < i + 1; j++) {
            matrix[i][j] = stof(words[i * dimension + j]);
        }
    }
    return matrix;
}

std::vector<std::vector<float>> getNodes(string filename) {
    string cline;
    int dimension;
    // Read from the text file
    ifstream MyReadFile(filename);

    // Use a while loop together with the getline() function to read the file line by line
    while (getline(MyReadFile, cline)) {
        if (cline.find("DIMENSION") != string::npos) {
            dimension = stoi(cline.substr(cline.find(":") + 1));
        }
        // Output the text from the file
        bool isFound = cline.find("NODE_COORD_SECTION") != string::npos;
        if (isFound) {
            break;
        }
    };

    std::vector<std::vector<float>> matrix(dimension, std::vector<float>(2, 0));
    int i = 0;

    while (getline(MyReadFile, cline)) {
        bool isFound = cline.find("EOF") != string::npos;
        if (isFound) {
            break;
        }
        std::vector<std::string> words{};
        size_t pos = 2;
        while ((pos = cline.find(" ")) != string::npos) {
            words.push_back(cline.substr(0, pos));
            cline.erase(0, pos + 1);
        }
        words.push_back(cline);
        matrix[i][0] = stof(words[1]);
        matrix[i][1] = stof(words[2]);
        i++;
    };
    MyReadFile.close();
    return matrix;
};

std::vector<std::vector<float>> getLowerTriangularMatrix(std::vector<std::vector<float>> nodes) {
    int dimension = nodes.size();
    std::vector<std::vector<float>> matrix(dimension, std::vector<float>(dimension, 0));
    for (int i = 0; i < dimension; i++) {
        for (int j = 0; j < i + 1; j++) {
            matrix[i][j] = euclideanDistance(nodes[i][0], nodes[i][1], nodes[j][0], nodes[j][1]);
        }
    }
    return matrix;
};

float euclideanDistance(float x1, float y1, float x2, float y2) {
    return sqrt(pow(x2 - x1, 2) + pow(y2 - y1, 2));
};
