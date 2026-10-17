# fetch Google test dependency
include(FetchContent)
set(INSTALL_GTEST OFF)
FetchContent_Declare(
  googletest
  GIT_REPOSITORY https://github.com/google/googletest.git
  GIT_TAG        v1.17.0
  FIND_PACKAGE_ARGS NAMES GTest
)
FetchContent_MakeAvailable(googletest)

# compile test suite 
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
