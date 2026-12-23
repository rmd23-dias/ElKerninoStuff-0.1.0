cmake_minimum_required(VERSION 3.20)

set(basename "elkernino_elf_diag")
project(${basename} C CXX ASM)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

if(NOT DEFINED D_PS5SDK)
    if(DEFINED ENV{PS5SDK})
        set(D_PS5SDK "$ENV{PS5SDK}")
    else()
        message(FATAL_ERROR "Set PS5SDK to the root of the PS5Dev/PS5SDK checkout")
    endif()
endif()

set(D_CWD "${CMAKE_CURRENT_SOURCE_DIR}")

include_directories(SYSTEM "${D_PS5SDK}")
include_directories(SYSTEM "${D_PS5SDK}/include")

add_executable(${PROJECT_NAME})
set_target_properties(${PROJECT_NAME} PROPERTIES
    OUTPUT_NAME "elkernino_elf_diag.elf"
    RUNTIME_OUTPUT_DIRECTORY "${D_CWD}/bin"
)

if(NOT "${CMAKE_C_COMPILER_ID}" MATCHES "[Cc]lang")
    message(FATAL_ERROR "PS5SDK example must be built with Clang")
endif()

target_sources(${PROJECT_NAME} PRIVATE "${D_CWD}/src/elf_diag.c")
target_link_directories(${PROJECT_NAME} PUBLIC "${D_PS5SDK}/lib")
target_link_libraries(${PROJECT_NAME} PUBLIC ps5sdk_crt)
