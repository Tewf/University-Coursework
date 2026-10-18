# Google Test, from the copy vendored in third_party/, and the tests program.
# Vendored rather than fetched or found: the hand-in then builds on a machine
# with no network and no GTest package, which is the one case that costs.
set(GOOGLETEST_VERSION 1.17.0)  # googletest/CMakeLists.txt reads it; set by the upstream root otherwise
set(INSTALL_GTEST OFF)
add_subdirectory("${CMAKE_CURRENT_SOURCE_DIR}/third_party/googletest/googletest" EXCLUDE_FROM_ALL)
if(NOT TARGET GTest::gtest_main)
  add_library(GTest::gtest_main ALIAS gtest_main)
endif()

# One tests program from every .cpp in tests/; CTest sees each test by name.
file(GLOB TEST_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/tests/*.cpp")
if(NOT TEST_SOURCES)
  message(STATUS "tests/ holds no .cpp file yet: no tests target")
  return()
endif()

enable_testing()
add_executable(tests ${TEST_SOURCES})
target_link_libraries(tests PRIVATE project_library GTest::gtest_main project_warnings)

include(GoogleTest)
gtest_discover_tests(tests)
