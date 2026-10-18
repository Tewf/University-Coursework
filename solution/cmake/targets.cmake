# The library from src/ with its headers in include/, and one executable per
# file in apps/; sources are found by folder and re-read at each build.
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

include(${CMAKE_CURRENT_LIST_DIR}/compiler-options.cmake)
find_package(Threads REQUIRED)

file(GLOB_RECURSE LIBRARY_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.cpp")
if(LIBRARY_SOURCES)
  add_library(project_library STATIC ${LIBRARY_SOURCES})
  set(library_scope PUBLIC)
  target_link_libraries(project_library PRIVATE project_warnings)
  set_target_properties(project_library PROPERTIES
    OUTPUT_NAME ${PROJECT_NAME} POSITION_INDEPENDENT_CODE ON)
else()
  add_library(project_library INTERFACE)
  set(library_scope INTERFACE)
endif()
target_include_directories(project_library ${library_scope} "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(project_library ${library_scope} Threads::Threads)

file(GLOB APP_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/apps/*.cpp")
foreach(app_source IN LISTS APP_SOURCES)
  get_filename_component(app_name "${app_source}" NAME_WE)
  add_executable(${app_name} "${app_source}")
  target_link_libraries(${app_name} PRIVATE project_library project_warnings)
endforeach()
