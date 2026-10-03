// Q2 and Q3: ten threads each print a greeting, kept in an array and all
// joined before main returns. Run it several times: the lines come out
// mixed differently each time.

#include <iostream>
#include <thread>

void print_hello_world() {
    std::cout << "Hello world" << std::endl;
}

int main() {
    const int thread_count = 10;
    // A default-built std::thread runs nothing; assigning a new one starts it.
    std::thread threads[thread_count];
    for (int i = 0; i < thread_count; i++) {
        threads[i] = std::thread(print_hello_world);
    }
    for (int i = 0; i < thread_count; i++) {
        threads[i].join();
    }
    return 0;
}
