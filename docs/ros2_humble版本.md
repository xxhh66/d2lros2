# ROS2_humble版本教程

## 1. 安装

```bash
# 一键安装
wget http://fishros.com/install -O fishros && . fishros
```

### 1.1 ROS2初体验

通过几个简单的小例子来体验ROS2软件库和工具集。

+ 游戏1:你说我听

游戏内容：很简单，我们启动两个节点，一个节点负责发消息(说)，一个节点负责收消息（听）。

1. 启动一个终端Ctrl+Alt+T

2. 启动倾听者

   ```
   ros2 run demo_nodes_py listener
   ```

3. **启动一个新终端Ctrl+Alt+T**

4. 启动说话者

   ```
   ros2 run demo_nodes_cpp talker
   ```

观察一下现象，talker节点每数一个数，倾听节点每一次都能听到一个，是不是很神奇。

![image-20220603124845382](assets/image-20220603124845382.png)

+ 游戏2:涂鸦乌龟

游戏内容：启动海龟模拟器，启动海龟遥控器，控制海龟在地图上画出任意轨迹即可。

> 本来是控制海龟画个五角星的，但经过手动多次尝试，发现太难了。大家有时间可以试试，有搞定的可以发个图在群里分享一下。

1. 启动海龟模拟器

打开终端Ctrl+Alt+T,输入下面的指令

```
ros2 run turtlesim turtlesim_node
```

就可以看到这样的界面

![image-20210720123734477](assets/image-20210720123734477.png)

2. 启动海龟遥控器

点一下原来的终端输入Ctrl+Shift+T 打开一个新的标签页输入

```
ros2 run turtlesim turtle_teleop_key
```

你可以看到这样子的界面

![image-20210720124022925](assets/image-20210720124022925.png)

这个时候你就可以使用上下左右去遥控海龟了，快试一试吧。

![image-20210720125026860](assets/image-20210720125026860.png)

+ RQT可视化

保持前面两个游戏在运行状态，打开终端，输入rqt。

```bash
rqt
```

打开之后的窗口如下图，空空如也，不要担心，因为我们没有选插件的原因。

![image-20220603124701935](assets/image-20220603124701935.png)

+ 选择插件

这里我们可以选择现有的几个RQT插件来试一试，可以看到和话题、参数、服务、动作四大通信组件相关的工具都有，还有一些可视化、日志和系统计算图等相关的。

![image-20220603124722852](assets/image-20220603124722852.png)

+ Introspection / Node Graph

<img src="assets/image-20220603124742399.png" alt="image-20220603124742399" style="zoom:50%;" />

打开后就可以看到上面几个节点之间的数据关系了，是不是很方便的工具。

![image-20220603125332498](assets/image-20220603125332498.png)

### 1.2 版本查询

```bash
echo $ROS_VERSION
> 2

echo $ROS_DISTRO
> humble

# 打印当前 Shell 环境中的所有环境变量
printenv
printenv |grep ROS
> ROS_VERSION=2
ROS_PYTHON_VERSION=3
ROS_LOCALHOST_ONLY=0
ROS_DISTRO=humble

printenv |grep AMENT
AMENT_PREFIX_PATH=/opt/ros/humble

# export 临时修改环境变量
export AMENT_PREFIX_PATH=/opt/ros
#永久修改
nano ~/.bashrc
AMENT_PREFIX_PATH=/opt/ros
source ~/.bashrc
```

在Linux中以.开头的文件或文件夹是隐藏文件或文件夹。

## 2. 节点

### 2.1 python 实现

`RCUTILS_CONSOLE_OUTPUT_FORMAT`控制日志输出格式，

```bash
{severity}：日志级别（如 INFO, WARN）。
{message}：日志正文。
{name}：Logger 名称。
{time}：时间戳（秒，浮点数）。
{time_as_nanoseconds}：时间戳（纳秒，整数）。
{date_time_with_ms}：易读的日期时间（如 2024-06-11 09:29:19.304）。
{function_name}：函数名。
{file_name}：源文件完整路径。
{short_file_name}：仅源文件名（不含路径）。
{line_number}：行号。

export RCUTILS_CONSOLE_OUTPUT_FORMAT="[{function_name}:{line_number}] : {message}"
```



### 2.2 C++

`vscode`解决无法引入`#include "rclcpp/rclcpp.hpp"`问题。`ctrl+shift+p`选择 `Preferences: Open User Settings (JSON)`，在里面加：

```json
{"C_Cpp.default.includePath": [
    "${workspaceFolder}/**",
    "/opt/ros/humble/include/**",
    "/usr/include/**"
],
"C_Cpp.default.cppStandard": "c++14",
"C_Cpp.default.compilerPath": "/usr/bin/gcc",
"C_Cpp.default.intelliSenseMode": "linux-gcc-x64",
    "[python]": {
        "diffEditor.ignoreTrimWhitespace": false,
        "editor.defaultColorDecorators": "never"
    },
    "editor.mouseWheelZoom": true
}
```



### 2.3 功能包Package

> 功能包是 ROS2 中组织代码的最小单位，把实现某一项具体功能所需的节点、消息、配置、启动文件等打包在一起，方便编译、复用、分发和管理。

+ python 功能包

```bash
# 1. 建工作空间
mkdir -p ~/chapt2_package && cd ~/chapt2_package

# 2. 建 Python 包（含节点模板和依赖）
ros2 pkg  create hello_node_pkg --build-type ament_python --license Apacahe-2.0

# 3. 回根目录编译
cd chapt2_package/hello_node_pkg/hello_node_pkg
touch HelloNode.py

# HelloNode.py
import rclpy
from rclpy.node import Node

def HelloNode():
    # 调用rclpy初始化函数
    rclpy.init()
    node  = Node("HelloNode")
    node.get_logger().info("Hello Python Node ~~~")
    rclpy.spin(node=node)
    rclpy.shutdown()
    
# 修改setup.bash
    entry_points={
        'console_scripts': [
            'hello_node（节点名） = hello_node_pkg.HelloNode:HelloNode'
        ],
    },
# 依赖 chapt2_package/hello_node_pkg/package.xml
<depend>rclpy</depend>

# 4. source 并运行
#　编译
colcon build 
# 修改setup.bash
source install/setup.bash
# ros2 run my_pkg(包) my_node（节点）
ros2 run hello_node_pkg hello_node
```

+ C++ 功能包

```bash
# 1. 建工作空间
mkdir -p ~/chapt2_package && cd ~/chapt2_package

# 2. 建 Python 包（含节点模板和依赖）
ros2 pkg  create hello_c_node --build-type ament_cmake --license Apacahe-2.0

# 3. 回根目录编译
cd chapt2_package/hello_c_node/src/
touch hello_c_node.cpp

# hello_c_node.cpp
#include "rclcpp/rclcpp.hpp"

int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    auto node = std::make_shared<rclcpp::Node>("hello_c_node");
    RCLCPP_INFO(node->get_logger(), "Hello C++ Node!~~~~");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}
    
# 依赖 chapt2_package/hello_c_node/package.xml
  <depend>rclcpp</depend>

# 4. source 并运行
#　编译
colcon build 
# 修改setup.bash
source install/setup.bash
# ros2 run my_pkg(包) my_node（节点）
ros2 run hello_c_node hello_c_node
```

> 重点！！
>
> ros2 run 功能包名 功能包可执行文件名。

### 2.4 多功能包workspace

```bash
# 创建文件夹 &&　切换文件夹
mkdir -p chapt2_ws/src
cd chapt2_ws/src

# 创建功能包

# 编译、安装
colcon build --packages-select hello_node_pkg
source install/setup.bash

# 运行
ros2 run hello_node_pkg hello_node
ros2 run hello_c_node hello_c_node
```

### 2.5 面向对象编程

> 继承

```python
# chapt2_ws/src/hello_node_pkg/hello_node_pkg/person_node
import rclpy
from rclpy.node import Node

class PersonNode(Node):
    def __init__(self,node_name:str,name_value:str,age_value:int)->None:
        print("PersonNode __init__")
        super().__init__(node_name)
        self.name = name_value
        self.age = age_value

    def eat(self,food_name:str):
        """方法：吃东西

        Args:
            food_name : 食物名字
        """
        self.get_logger().info(f"{self.name} ,{self.age}岁，爱吃 {food_name}。")

def main():
    rclpy.init()
    node = PersonNode("person_node","法外狂徒张三",18)
    node.eat("麻辣烫")
    rclpy.spin(node)
    rclpy.shutdown(node)
```

```python
# chapt2_ws/src/hello_node_pkg/hello_node_pkg/write_node.py
from .person_node import PersonNode
import rclpy
from rclpy.node import Node
class WriterNode(PersonNode):
    def __init__(self,node_name:str,name_value:str,age_value:int,book:str)->None:
        print("WriterNode __init__")
        super().__init__(node_name,name_value,age_value)
        self.book = book

def main():
    rclpy.init()
    node = WriterNode("writer_node","法外狂徒张三",18,"西游记")
    node.eat("麻辣烫+1")
    rclpy.spin(node)
    rclpy.shutdown(node)
```

```bash
#  编译
colcon build --packages-select hello_node_pkg
# 添加环境
source install/setup.bash
# 测试
ros2 run hello_node_pkg person_node 
ros2 run hello_node_pkg write_node 
```



## 6. 仿真
### 6.1 `Rviz`

```bash
# 查看系统版本
echo $ROS_DISTRO
humble
# 安装 机器人状态和关节状态
ros-$ROS_DISTRO-robot-state-publisher
ros-$ROS_DISTRO-joint-state-publisher
```
> `ros-$ROS_DISTRO-robot-state-publisher`功能：发布机器人的整体状态（TF 坐标变换）它读取机器人的 URDF 模型文件，然后把机器人各个部件（连杆、关节、传感器等）之间的坐标变换（TF）发布到 /tf 和 /tf_static
> `ros-$ROS_DISTRO-joint-state-publisher`功能：发布关节状态（Joint State）;它负责生成关节的位置/速度/力数据，发布到 /joint_states 话题。robot_state_publisher 订阅这个话题，才知道每个关节转了多少度，进而计算 TF。



### 6.2 `URDF`创建机器人

urdf使用xml（Extensible Markup Language，可扩展标记语言）描述机器人的几何结构、传感器、执行器等信息；

```xml
<!-- <? 解析器指令 -->
<!-- 声明版本号xml version="1.0" -->
<!-- 声明文件字符编码 encoding="utf-8"-->
<?xml version="1.0" ?>
<!-- 第一版 FishBot URDF：直接描述机身和固定在机身上的 IMU。 -->
<robot name="fishbot">
    <!-- 基座机身刚体：圆柱半径 0.1 m，长度 0.2 m。 -->
    <link name="base_link">
    </link>
</robot>
```

①创建`fishbot_description`功能包

```bash
# 创建文件夹
mkdir -p chapt6_ws/src
# 切换文件夹
cd chapt6_ws/src
# 创建ros2 功能包 
ros2 pkg create fishbot_description --build-type ament_cmake --license Apache-2.0
```

② 创建机器人`first_reboot.urdf`

```bash
# 切换文件夹
cd chapt6_ws/src/fishbot_description
# 创建urdf文件夹
mkdir urdf
# 创建机器人文件.urdf
touch first_reboot.urdf
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- 第一版 FishBot URDF：直接描述机身和固定在机身上的 IMU。 -->
<robot name="fishbot">
    <!-- 基座机身刚体：圆柱半径 0.1 m，长度 0.2 m。 -->
    <link name="base_link">
        <visual>        
            <!-- visual 的 origin 表示几何体相对于 link 坐标系的位姿。 -->
            <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0"/>
            <geometry>
                <!-- length 沿局部 Z轴，radius 为圆柱半径。 -->
                <cylinder radius="0.1" length="0.2"/>
            </geometry>
            <!-- RGBA 最后一项为透明度，0 为透明，1 为不透明。 -->
            <material name="white">
                <color rgba="1.0 1.0 1.0 0.5"/>
            </material>
        </visual>   
    </link>

    <!-- IMU 刚体：用 2 cm 正方体近似传感器外形。 -->
    <link name="imu_link">
        <visual>
            <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0"/>
            <geometry>
                <box size="0.02 0.02 0.02"/>
            </geometry>

            <material name="black">
                <color rgba="0.0 0.0 0.0 0.5"/>
            </material>
        </visual>
    </link>

    <!-- fixed 关节表示 IMU 与机身刚性连接，不允许相对运动。 -->
    <joint name="imu_joint" type="fixed">
        <parent link="base_link"/>
        <child link="imu_link"/>
        <!-- 相对于 base_link 位于 Z 正方向 0.03 m 处。 -->
        <origin xyz="0.0 0.0 0.03" rpy="0.0 0.0 0.0"/>
    </joint>
</robot>
```

```bash
cd chapt6_ws/src/fishbot_description/urdf
urdf_to_graphviz first_robot.urdf
```

 <img src="assets/image-20261224214903503.png" alt="image-20261224214903503" style="zoom:80%;" />

### 6.3 `RViz`显示机器人

```bash
# ctrl+shift+T 打开控制台
rviz2

# 打开可视化节点
rqt
# 节点
/robot_state_publisher
/joint_state_publisher

# 安装 机器人状态和关节状态
ros-$ROS_DISTRO-robot-state-publisher
ros-$ROS_DISTRO-joint-state-publisher

# 创建launch 文件夹
cd chapt6_ws/src/fishbot_description
mkdir launch 
touch display_robot.launch.py

```

![image-20261224215312387](assets/image-20261224215312387.png)

![image-20261224215712296](assets/image-20261224215712296.png)![image-20261224215813506](assets/image-20261224215813506.png)

```bash
# 文件结构
fishbot_description/
├── package.xml
├── CMakeLists.txt
├── urdf/
│   └── first_robot.urdf          # 6.2.1 已写好的机器人模型
├── launch/
│   └── display_robot.launch.py   # 本节核心：一键启动
└── config/
    └── display_robot_model.rviz  # 在 RViz 里配置后“另存”生成，不手写

# 编译
# 1. 安装两个发布节点（若已装可跳过）
sudo apt install ros-$ROS_DISTRO-robot-state-publisher
sudo apt install ros-$ROS_DISTRO-joint-state-publisher

# 2. 回到工作空间根目录编译
cd chapt6_ws
colcon build --packages-select fishbot_description
source install/setup.bash

# 3. 一键启动
ros2 launch fishbot_description display_robot.launch.py
```



```python
# display_robot.launch.py
import os
import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # 1. 获取功能包安装后的 share 目录
    urdf_package_path = get_package_share_directory('fishbot_description')

    # 2. 拼接 URDF 与 RViz 配置文件的绝对路径
    default_urdf_path = os.path.join(
        urdf_package_path, 'urdf', 'first_robot.urdf')
    default_rviz_config_path = os.path.join(
        urdf_package_path, 'config', 'display_robot_model.rviz')

    # 3. 声明一个 model 参数，方便启动时替换 URDF 路径
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
        name='model',
        default_value=str(default_urdf_path),
        description='加载的模型文件绝对路径'
    )

    # 4. 用 cat 读取 URDF 文件内容，再包装成参数值对象
    #    robot_state_publisher 需要的是“URDF 内容”，不是文件路径
    substitutions_command_result = launch.substitutions.Command(
        ['cat ', launch.substitutions.LaunchConfiguration('model')])
    robot_description_value = launch_ros.parameter_descriptions.ParameterValue(
        substitutions_command_result, value_type=str)

    # 5. 节点一：robot_state_publisher
    #    读取 URDF，发布 /robot_description 话题和 /tf、/tf_static
    action_robot_state_publisher = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description_value}]
    )

    # 6. 节点二：joint_state_publisher
    #    发布 /joint_states（关节状态），供 robot_state_publisher 计算 TF
    action_joint_state_publisher = launch_ros.actions.Node(
        package='joint_state_publisher',
        executable='joint_state_publisher'
    )

    # 7. 节点三：rviz2，用 -d 加载保存好的 RViz 配置
    action_rviz_node = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', default_rviz_config_path]
    )

    # 8. 把所有动作组装成 LaunchDescription 返回
    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        action_robot_state_publisher,
        action_joint_state_publisher,
        action_rviz_node
    ])

```



```cmake
# 修改 cmake
install(DIRECTORY launch urdf config
  DESTINATION share/${PROJECT_NAME}
)

```

