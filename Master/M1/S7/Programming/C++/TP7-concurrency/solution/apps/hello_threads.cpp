// Q1: two threads each print a greeting; main waits for both before returning.

#include <iostream>
#include <thread>

void print_hello_world() {
    std::cout << "Hello world" << std::endl;
}

int main() {
    std::thread t1(print_hello_world);
    std::thread t2(print_hello_world);

    // join() blocks until that thread has finished. A std::thread still
    // joinable when it is destroyed ends the program with std::terminate.
    t1.join();
    t2.join();

    return 0;
}
