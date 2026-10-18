# The warning flags and the sanitizers, on an INTERFACE target linked to our
# code only, so a fetched or vendored library is not held to -Werror.
add_library(project_warnings INTERFACE)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  target_compile_options(project_warnings INTERFACE -Wall -Wextra -Wpedantic -Werror)
  if(WARN_EFFCXX)
    target_compile_options(project_warnings INTERFACE -Weffc++)
  endif()
  if(ENABLE_SANITIZERS)
    target_compile_options(project_warnings INTERFACE
      -fsanitize=address,undefined -fno-omit-frame-pointer)
    target_link_options(project_warnings INTERFACE -fsanitize=address,undefined)
  endif()
elseif(MSVC)
  target_compile_options(project_warnings INTERFACE /W4 /WX)
endif()
