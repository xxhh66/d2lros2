#!/bin/bash
pkill -9 -f gzserver; pkill -9 -f gzclient; pkill -9 -f gazebo
rm -f ~/.gazebo/*.lock
echo "Gazebo 已清理"

# 1. 编译（建议先清理，如果改了 xacro/URDF 或 launch）
colcon build --symlink-install

# 2. 加载环境
source install/setup.bash

# 3. 强制使用 RTX 4060 独显渲染 + 启动 Gazebo
export __NV_PRIME_RENDER_OFFLOAD=1
export __GLX_VENDOR_LIBRARY_NAME=nvidia

ros2 launch fishbot_description gazebo.launch.py