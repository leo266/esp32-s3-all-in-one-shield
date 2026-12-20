cmake_minimum_required(VERSION 3.22)

# This delivery includes its two external components as local source.
# Do not resolve or download anything from the component registry.
set(ENV{IDF_COMPONENT_MANAGER} "0")
set(IDF_TARGET "esp32s3" CACHE STRING "Target chip")
set(PROJECT_VER "1.1.0")

set(CMAKE_NINJA_FORCE_RESPONSE_FILE ON CACHE BOOL "Use response files on Windows" FORCE)
set(CMAKE_C_USE_RESPONSE_FILE_FOR_INCLUDES 1)
set(CMAKE_CXX_USE_RESPONSE_FILE_FOR_INCLUDES 1)

include($ENV{IDF_PATH}/tools/cmake/project.cmake)
if(NOT IDF_VERSION_MAJOR EQUAL 6 OR NOT IDF_VERSION_MINOR EQUAL 1)
    message(FATAL_ERROR "Use ESP-IDF 6.1.x for this project.")
endif()
if(NOT IDF_TARGET STREQUAL "esp32s3")
    message(FATAL_ERROR "This firmware requires an ESP32-S3 N16R8 board.")
endif()
project(camera_live_preview)
