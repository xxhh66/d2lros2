cmake_minimum_required(VERSION 3.8)

set(PROJECT_NAME hello_fishros)
project(${PROJECT_NAME})

find_package(rclcpp REQUIRED)

set(EXECUTABLE_NAME ${PROJECT_NAME}_node)

add_executable(${EXECUTABLE_NAME} hello_fishros.cpp)
target_link_libraries(${EXECUTABLE_NAME} rclcpp::rclcpp)

# 可执行文件输出到构建目录下的 bin/
set_target_properties(${EXECUTABLE_NAME} PROPERTIES
  RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin
)

install(TARGETS ${EXECUTABLE_NAME}
  DESTINATION lib/${PROJECT_NAME}
)

# ament_package()