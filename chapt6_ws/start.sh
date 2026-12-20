#!/bin/bash

# 编译
colcon build
# 加载环境
source install/setup.bash
# 运行脚本
ros2 launch fishbot_description gazebo.launch.py