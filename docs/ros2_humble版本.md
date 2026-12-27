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

### 2.6 `launch`文件

#### 2.6.1 launch 文件是什么

`launch`文件功能：启动多个节点、设置参数、话题重定向、条件执行、节点分组、包含其他`launch`文件。

`launch` 文件是**用代码描述 “一次启动要做哪些事”**的脚本。它本身不是节点，而是 “启动器”，由 `ros2 launch` 解释执行。没有 `launch` 文件时，显示一次机器人模型要开三个终端：

```bash
ros2 run robot_state_publisher robot_state_publisher --ros-args -p robot_description:="$(xacro model.urdf.xacro)"
ros2 run joint_state_publisher joint_state_publisher
ros2 run rviz2 rviz2 -d config/display_robot_model.rviz
```

而且 `robot_description` 这样的长参数几乎没法在终端里手敲。launch 文件把这些固定下来：

| 能力                            | 对应代码                                 |
| :------------------------------ | :--------------------------------------- |
| 一次启动多个节点                | `launch_ros.actions.Node(...)`           |
| 给节点传参数                    | `parameters=[{...}]`                     |
| 给节点传命令行参数              | `arguments=[...]`                        |
| 声明可在启动时覆盖的变量        | `DeclareLaunchArgument`                  |
| 读取启动时传入的值              | `LaunchConfiguration('model')`           |
| 启动时再执行 `shell` 命令取结果 | `launch.substitutions.Command([...])`    |
| 包含另一个 `launch` 文件        | `IncludeLaunchDescription`               |
| 按事件顺序启动                  | `RegisterEventHandler` + `OnProcessExit` |

所以 `launch` 文件的价值是：**一条命令复现整套环境，参数集中管理，可以在命令行临时覆盖，避免每台机器手敲一遍。**

对比

| 传统方式                   | launch文件方式                  |
| -------------------------- | ------------------------------- |
| 手动执行多条`ros2 run`命令 | 一条ros2 launch命令启动整个系统 |
| 容易遗漏节点或配置参数     | 配置文件版本控制、可复现        |
| 无法集中管理参数           | 参数统一配置文件中              |
| 节点通信关系不明确         | 明确的拓扑结构                  |

#### 2.6.2 `launch`实现

1. 文件说明

​	`python` 格式的 `Launch` 文件不是普通 `Python` 脚本，而是基于 `ROS2` 官方提供的`launch`和`launch_ros`两个 `Python` 库编写的专用配置脚本，`ROS2` 会通过专属解析器执行，无需手动调用 `Python` 解释器。

python 格式的 Launch 文件不是普通 Python 脚本，而是基于 ROS2 官方提供的launch和launch_ros两个 Python 库编写的专用配置脚本，ROS2 会通过专属解析器执行，无需手动调用 Python 解释器。

Python 格式的 Launch 文件**不是普通 Python 脚本**，而是基于 ROS2 官方提供的`launch`和`launch_ros`两个 Python 库编写的**专用配置脚本**，ROS2 会通过专属解析器执行，无需手动调用 Python 解释器。

2.  `Python Launch` 文件

+ 固定存放位置
  先在你的 `ROS2` 功能包(`fishbot_description`)根目录下，新建`launch`文件夹（ROS2 强制规范，名称必须是launch），后续所有 `Python Launch` 文件都放在这里。

```bash
└── fishbot_description
    ├── CMakeLists.txt
    ├── config
    ├── include
    ├── launch
    ├── package.xml
    ├── src
    ├── urdf
    └── world
```

+ 新建文件
  在`launch`文件夹中，新建文件`simple_launch.py`（文件名自定义，后缀必须是`.py`），这核心配置文件。

+ 编写`launch`文件

```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_share = get_package_share_directory('fishbot_description')

    model_path = os.path.join(
        pkg_share, 'urdf', 'fishbot', 'fishbot.urdf.xacro')
    rviz_path = os.path.join(
        pkg_share, 'config', 'display_robot_model.rviz')

    robot_description = ParameterValue(
        Command(['xacro ', model_path]),
        value_type=str,
    )

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
        ),
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_path],
        ),
    ])

```

+ cmake文件

```cma
install(DIRECTORY launch urdf config
        DESTINATION share/${PROJECT_NAME})
```

+ 运行

```bash
cd ~/d2lros2/chapt6_ws
colcon build --packages-select fishbot_description
source install/setup.bash
ros2 launch fishbot_description display_robot.launch.py
```



## 6. 仿真

> 系统以 URDF（统一机器人描述格式）构建机器人的几何与运动学模型，通过 Gazebo 提供高保真的物理引擎与传感器仿真环境，并借助 RViz2 实现机器人状态、坐标变换及传感器数据的实时可视化。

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

#### 6.2.1 `URDF`创建过程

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

#### 6.2.2 `urdf`说明

> URDF 本质上是一棵树：节点是 link（零件），边是 joint（连接），每个零件再挂三类属性。全部标签都在描述 “有哪些零件、怎么连、每个零件的视觉、碰撞、动力学”

| 标签      | 描述什么                                           | 关键属性 / 子标签                                            |
| :-------- | :------------------------------------------------- | :----------------------------------------------------------- |
| `<robot>` | 整台机器人（根元素，只能有一个，相当于树的根容器） | `name` 机器人名；可加 `xmlns:xacro`；内部放 link、joint 和扩展标签 |
| `<link>`  | 一个刚体部件（车身、轮子、雷达……）                 | `name` 唯一；子标签 `visual`、`collision`、`inertial`        |
| `<joint>` | 两个部件之间的连接，同时定义相对位姿与运动方式     | `name`、`type`；子标签 `parent`、`child`、`origin`、`axis`、`limit` 等 |

+ `link`

| 子标签        | 描述什么                                    | 典型内容                           | 说明                                                 |
| :------------ | :------------------------------------------ | :--------------------------------- | :--------------------------------------------------- |
| `<visual>`    | **外观**：只影响 RViz/Gazebo 里看起来什么样 | `origin` + `geometry` + `material` | 可以有多个（同一零件多块外观）                       |
| `<collision>` | **碰撞体**：物理引擎用来算碰撞的形状        | `origin` + `geometry`              | 通常比 visual 简化（圆柱近似、少用 mesh）            |
| `<inertial>`  | **动力学属性**：质量、质心、惯性张量        | `origin` + `mass` + `inertia`      | 仿真必需；缺了 Gazebo 会按默认质量处理，运动表现失真 |

+ `joint`

| 子标签                                   | 描述什么                                                   | 写法                                                         |
| :--------------------------------------- | :--------------------------------------------------------- | :----------------------------------------------------------- |
| `<parent link="..."/>`                   | 父部件（靠树根一侧）                                       | 必填                                                         |
| `<child link="..."/>`                    | 子部件（远离树根一侧）                                     | 必填                                                         |
| `<origin xyz rpy>`                       | 子部件坐标系相对父部件的**平移 + 旋转**                    | `xyz="0 0 0.03" rpy="0 0 0"`（米、弧度）                     |
| `<axis xyz>`                             | 运动轴（绕哪个轴转 / 沿哪个轴滑）                          | 默认 `1 0 0`；轮子常配 `rpy="${pi/2} 0 0"` 让圆柱轴对齐      |
| `<limit lower upper effort velocity>`    | 运动范围与能力：角度 / 位移上下限、最大力 / 力矩、最大速度 | `revolute`、`prismatic` 必填；`continuous` 只需 `effort`、`velocity` |
| `<mimic joint multiplier offset>`        | 本关节 “跟随” 另一个关节运动                               | 夹爪两指、并联机构常用                                       |
| `<dynamics damping friction>`            | 阻尼与摩擦                                                 | 需要更真实的关节手感时加                                     |
| `<calibration>` 与 `<safety_controller>` | 零位标定、安全限位                                         | 一般用于实际机器人，入门项目少用                             |

`joint` 不同形式，表示自由度不同：

| type         | 自由度 | 含义                         | 典型用途             |
| :----------- | :----- | :--------------------------- | :------------------- |
| `fixed`      | 0      | 固定连接，不能相对运动       | 传感器安装、雷达支架 |
| `revolute`   | 1      | 旋转，**有角度上下限**       | 机械臂关节、舵机     |
| `continuous` | 1      | 旋转，**无限位**（可一直转） | 差速轮、传送轮       |
| `prismatic`  | 1      | 直线滑动，有位移上下限       | 升降台、推杆         |
| `floating`   | 6      | 完全自由                     | 少用（如被抓取物体） |
| `planar`     | 2      | 在某一平面内平移 + 绕法向转  | 特殊机构             |

+ 几何形状、材质

| 标签                                | 描述什么                            | 写法                                                         |
| :---------------------------------- | :---------------------------------- | :----------------------------------------------------------- |
| `<geometry>`                        | 形状                                | `<box size="长 宽 高"/>`、`<cylinder radius length/>`、`<sphere球体 radius/>`、`<mesh 网格 filename="package://pkg/meshes/x.stl" scale="1 1 1"/>` |
| `<material>`                        | 颜色 / 贴图                         | `<color rgba="0.1 0.1 1.0 0.5"/>`（A 为透明度）；`<texture filename>` 只在 Gazebo 生效 |
| `<origin>`                          | 局部位姿（相对 link 原点或父 link） | `xyz` 平移（m），`rpy` 翻滚 - 俯仰 - 偏航（rad）             |
| `<mass value>`                      | 质量（kg）                          | `<mass value="0.5"/>`                                        |
| `<inertia ixx ixy ixz iyy iyz izz>` | 3×3 惯性张量（对称，6 个独立分量）  | 长方体 / 圆柱可用公式算，常封装成宏 `common_inertia.xacro`   |

+ 其他扩展`gazebo`、`ros2_control`等

| 标签                                                  | 作用                                                         |
| :---------------------------------------------------- | :----------------------------------------------------------- |
| `<gazebo reference="link名">`                         | 覆盖 URDF 没有的物理属性（摩擦、弹性）、加传感器、加插件，如 `libgazebo_ros_diff_drive.so` |
| `<ros2_control>`（ROS 2）或 `<transmission>`（ROS 1） | 声明关节的硬件接口与传动，给 ros2_control 使用               |
| `<gazebo>`（无 reference）                            | 场景 / 世界级配置，如插件、物理参数                          |

基本机器人描述

```xml
<robot name="first_robot">

  <!-- 零件 1：车身 -->
  <link name="base_link">
    <visual>
      <origin xyz="0 0 0" rpy="0 0 0"/>
      <geometry><cylinder length="0.12" radius="0.10"/></geometry>
      <material name="white"><color rgba="1 1 1 0.5"/></material>
    </visual>
    <collision>
      <geometry><cylinder length="0.12" radius="0.10"/></geometry>
    </collision>
    <inertial>
      <origin xyz="0 0 0"/>
      <mass value="0.5"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
  </link>

  <!-- 零件 2：IMU -->
  <link name="imu_link">
    <visual><geometry><box size="0.02 0.02 0.02"/></geometry></visual>
  </link>

  <!-- 连接：车身 → IMU，固定，向上 3cm -->
  <joint name="imu_joint" type="fixed">
    <parent link="base_link"/>
    <child  link="imu_link"/>
    <origin xyz="0 0 0.03" rpy="0 0 0"/>
  </joint>
</robot>

```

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

+ 编写`launch`文件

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

+ 修改CMakeLists.txt

```cmake
# 修改 cmake
install(DIRECTORY launch urdf config
  DESTINATION share/${PROJECT_NAME}
)

```

![image-20261227215604900](assets/image-20261227215604900.png)

### 6.4 `xacro`简化`urdf`

说明：

`xacro`（`XML Macro`）是基于`XML`的宏文件，用于简化URDF文件的创建和维护，使用它可以将部件定义为宏，在需要的时候进行调用即可。

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="first_robot">

  <!-- 身体：圆柱，尺寸由参数决定 -->
  <xacro:macro name="base_link" params="length radius">
    <link name="base_link">
      <visual>
        <origin xyz="0 0 0" rpy="0 0 0" />
        <geometry>
          <cylinder length="${length}" radius="${radius}" />
        </geometry>
        <material name="white">
          <color rgba="1.0 1.0 1.0 0.5" />
        </material>
      </visual>
    </link>
  </xacro:macro>

  <!-- IMU：link + joint 一起封装，名字与位置都参数化 -->
  <xacro:macro name="imu_link" params="imu_name xyz">
    <link name="${imu_name}_link">
      <visual>
        <origin xyz="0 0 0" rpy="0 0 0" />
        <geometry>
          <box size="0.02 0.02 0.02" />
        </geometry>
        <material name="black">
          <color rgba="0 0 0 0.5" />
        </material>
      </visual>
    </link>

    <joint name="${imu_name}_joint" type="fixed">
      <parent link="base_link" />
      <child  link="${imu_name}_link" />
      <origin xyz="${xyz}" rpy="0 0 0" />
    </joint>
  </xacro:macro>

  <!-- 调用：身体一次，IMU 两次 -->
  <xacro:base_link length="0.12" radius="0.10" />
  <xacro:imu_link imu_name="imu_up"   xyz="0 0  0.03" />
  <xacro:imu_link imu_name="imu_down" xyz="0 0 -0.03" />
</robot>

```

1. 安装xacro包

```bash
# 安装
sudo apt install ros-$ROS_DISTRO-xacro
```

2. 用法

| 标签                       | 作用                                                | 一句话示例                                                   |
| :------------------------- | :-------------------------------------------------- | :----------------------------------------------------------- |
| **`<xacro:property>`**     | 定义 “常量” 或 “XML 片段”                           | `<xacro:property name="r" value="0.1"/>`；`${r}` 引用        |
| **`<xacro:macro>`**        | **定义宏（函数）**，宏体不输出，只在调用时展开      | `<xacro:macro name="imu_link" params="name xyz">…</xacro:macro>` |
| **`<xacro:insert_block>`** | **宏内插入调用方传进来的 XML 块**                   | 配合 `params="*origin"`，内部 `<xacro:insert_block name="origin"/>` |
| `<xacro:include>`          | 引入另一个 xacro 文件（拆文件），可加 `ns` 命名空间 | `<xacro:include filename="sensor/imu.urdf.xacro" ns="imu"/>` |
| `<xacro:arg>`              | 声明命令行参数及其默认值                            | `<xacro:arg name="use_laser" default="true"/>`，用 `$(arg use_laser)` 取 |
| `<xacro:if>`               | 条件成立才输出内部内容                              | `<xacro:if value="${use_laser == 'true'}">…</xacro:if>`      |
| `<xacro:unless>`           | 条件不成立才输出                                    | 常用于 “没装雷达就不加雷达插件”                              |
| `<xacro:element>`          | 生成**名字动态**的标签                              | `<xacro:element xacro:name="${tag}">…</xacro:element>`       |
| `<xacro:attribute>`        | 生成**名字动态**的属性                              | `<xacro:attribute name="${k}" value="${v}"/>`                |

3. 显示

```xml
<!-- first_robot.xacro -->
<?xml version="1.0"?>

<!-- Xacro 版第一机器人示例：使用宏复用机身和多个 IMU 的定义。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="first_robot">
<!-- 定义机身宏：length 为高度，radius 为半径，单位均为米。 -->
<xacro:macro name="base_link" params="length radius">
    <link name="base_link">
        <visual>
            <origin xyz="0 0 0" rpy="0 0 0"/>
            <geometry>
                <cylinder length="${length}" radius="${radius}" />
            </geometry>
            <material name="white">
                <color rgba="1.0 1.0 1.0 0.5" />
            </material>
        </visual>
    </link>
</xacro:macro>

<!-- 定义 IMU 宏：imu_name 决定连杆和关节名称，xyz 决定安装位置。 -->
<xacro:macro name="imu_link" params="imu_name xyz">
<link name = "${imu_name}_link">
    <visual>
        <origin xyz="0 0 0" rpy="0 0 0"/>
        <geometry>
            <box size="0.02 0.02 0.02" />
        </geometry>
        <material name="black">
            <color rgba="0.0 0.0 0.0 0.5" />
        </material>    
    </visual>
</link>

<joint name="${imu_name}_joint" type="fixed">
    <parent link="base_link"/>
    <child link="${imu_name}_link"/>
    <origin xyz="${xyz}" rpy="0 0 0"/>
</joint>

</xacro:macro>

<!-- 调用宏生成机身，以及位于机身上下方的两个 IMU。 -->
<xacro:base_link length="0.12" radius="0.1"/>
<xacro:imu_link imu_name="imu_up" xyz="0.0 0.0 0.03"/>
<xacro:imu_link imu_name="imu_down" xyz="0.0 0.0 -0.03"/>
</robot>
```



```python
# launch文件
import os
import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # 获取功能包安装后位于 install/share 下的资源目录。
    # 后续配置文件和 URDF 路径都基于该目录构造。
    urdf_package_path = get_package_share_directory('fishbot_description')

    # 拼接默认模型文件和 RViz 配置文件的绝路径。
    default_urdf_path = os.path.join(
        urdf_package_path, 'urdf', 'fishbot', 'fishbot.urdf.xacro')

    default_rviz_config_path = os.path.join(
        urdf_package_path, 'config', 'display_robot_model.rviz')

    # 3. 声明一个 model 参数，方便启动时替换 URDF 路径
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
        name='model',
        default_value=str(default_urdf_path),
        description='加载的模型文件路径（.xacro 或 .urdf）'
    )

    # 4. 用 cat 读取 URDF 文件内容，再包装成参数值对象
    substitutions_command_result = launch.substitutions.Command(
        ['xacro ', launch.substitutions.LaunchConfiguration('model')])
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



```bash
# 编译
colcon build
# 添加环境
source install\setup.bash
# 启动launch
ros2 launch fishbot_description display_first_robot.launch.py model:=/home/ubuntu22/d2lros2/chapt6_ws/src/fishbot_description/urdf/first_robot.xacro
```



![image-20261227151818284](assets/image-20261227151818284.png)

### 6.5 机器人传感器

```bash
fishbot
├── base.urdf.xacro #本体
├── common_inertia.xacro #惯性参数
├── fishbot.ros2_control.xacro # 控制gazebo_ros2_control
├── fishbot.urdf.xacro # 顶层模型
├── actuator # 轮子
│   ├── caster.urdf.xacro
│   └── wheel.urdf.xacro
├── sensor # 传感器
│   ├── camera.urdf.xacro
│   ├── imu.urdf.xacro
│   ├── laser.urdf.xacro
└── plugins #插件
    ├── gazebo_control_plugin.xacro
    └── gazebo_sensor_plugin.xacro
```

#### 6.5.1 `imu`

>  <xacro:macro name="imu_xacro" params="xyz"> 参数通过总装时，<xacro:imu_xacro    xyz="0.0 0.0 0.02"/> 进行传参设置。

```xml
<?xml version="1.0"?>
<!-- FishBot IMU 传感器宏：使用立方体近似传感器外形。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
  <!-- xyz 为 IMU 相对于 base_link 的安装坐标。 -->
  <xacro:macro name="imu_xacro" params="xyz">
    <link name="imu_link">
      <!-- 可视化属性 -->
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
      
    <joint name="imu_joint" type="fixed">
      <parent link="base_link"/>
      <child link="imu_link"/>
      <origin xyz="${xyz}" rpy="0.0 0.0 0.0"/>
    </joint>
  </xacro:macro>
</robot>

```

#### 6.5.2 `laser`

> <xacro:macro name="laser_xacro" params="xyz">参数通过总装时，<xacro:laser_xacro  xyz="0.0 0.0 0.10"/>进行传参设置。

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
   <xacro:include filename="$(find fishbot_description)/urdf/fishbot/common_inertia.xacro" />
    <xacro:macro name="laser_xacro" params="xyz">
        <!-- ============雷达支撑杆================ -->
        <link name="laser_cylinder_link">
            <visual>
                <!-- 相对于原点的位置和姿态 -->
                <origin xyz="0 0 0" rpy="0 0 0" />
                <geometry>
                    <cylinder length="0.10" radius="0.01" />
                </geometry>
                <material name="black">
                    <color rgba="0.0 0.0 0.0 0.8" />
                </material>
            </visual>
        </link>

        <joint name="laser_cylinder_joint" type="fixed">
            <parent link="base_link" />
            <child link="laser_cylinder_link" />
            <origin xyz="${xyz}" />
        </joint>
        
        <!-- ============雷达================ -->
        <link name="laser_link">
            <visual>
                <!-- 相对于原点的位置和姿态 -->
                <origin xyz="0 0 0" rpy="0 0 0" />
                <geometry>
                    <cylinder length="0.02" radius="0.02" />
                </geometry>
                <material name="black">
                    <color rgba="0.0 0.0 0.0 0.8" />
                </material>
            </visual>
        </link>

        <joint name="laser_joint" type="fixed">
            <parent link="laser_cylinder_link" />
            <child link="laser_link" />
            <origin xyz="0 0 0.05" />
        </joint>

    </xacro:macro>

</robot>

```



#### 6.5.3 `camera`

> <xacro:macro name="camera_xacro" params="xyz"> 参数通过总装时，<xacro:camera_xacro xyz="0.10 0.0 0.075"/> 进行传参设置。

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
    <xacro:macro name="camera_xacro" params="xyz">
        <!-- ============相机模块================ -->
        <link name="camera_link">
            <!-- 可视化属性 -->
            <visual>
                <!-- 相对于原点的位置和姿态 -->
                <origin xyz="0 0 0.0" rpy="0 0 0" />
                <!-- 形状 -->
                <geometry>
                    <box size="0.02 0.10 0.02" />
                </geometry>
                <!-- 颜色 -->
                <material name="black">
                    <color rgba="0.0 0.0 0.0 0.8"/>
                </material>
            </visual>
        </link>
		
        <!-- 传感器camera连接 -->
        <joint name="camera_joint" type="fixed">
            <parent link="base_link" />
            <child link="camera_link" />
            <origin xyz="${xyz}" />
        </joint>
    </xacro:macro>
</robot>

```

#### 6.5.4 总装

`fishbot.urdf.xacro`总装引入机器人机身、传感器并

```xml
<?xml version="1.0"?>
<!-- FishBot 顶层模型：集中引入各部件，并通过宏完成整机组装。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="fishbot">

  <!-- 引入机身宏定义。 -->
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/base.urdf.xacro"/>

  <!-- 引入传感器宏：IMU、相机和二维激光雷达。 -->
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/imu.urdf.xacro"/>
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/camera.urdf.xacro"/>
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/laser.urdf.xacro"/>
    
  <!-- 对传感器进行传参，xyz 均为相对于 base_link 的安装坐标。 -->
  <xacro:base_xacro length="0.12" radius="0.1" />
  <xacro:imu_xacro    xyz="0.0 0.0 0.02"/>
  <xacro:camera_xacro xyz="0.10 0.0 0.075"/>
  <xacro:laser_xacro  xyz="0.0 0.0 0.10"/>
  
</robot>

```

### 6.6 执行机构：轮子

> actuator： 执行器



#### 6.6.1 驱动轮

> <xacro:macro name="wheel_xacro" params="wheel_name xyz"> 参数通过总装时，  <!-- 左右主动轮：左右对称安装，continuous 关节允许无限旋转。 -->  <xacro:wheel_xacro wheel_name="left_wheel" xyz="0.0 0.10 -0.06" />   <xacro:wheel_xacro wheel_name="right_wheel" xyz="0.0 -0.10 -0.06" />
> 进行传参设置。

```xml
<?xml version="1.0"?>

<!-- FishBot 主动轮宏：每次调用生成一个轮子连杆及旋转关节。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
    <!-- wheel_name 区分左右轮，xyz 为轮子相对于机身的安装位置。 -->
    <xacro:macro name="wheel_xacro" params="wheel_name xyz">
        <link name="${wheel_name}_link">
            <!-- 可视化属性 -->        
            <visual>
                <!-- 将圆柱轴线绕 X轴旋转，使轮子沿 Y轴方向安装。 -->
                <origin xyz="0.0 0.0 0.0" rpy="1.57079 0.0 0.0"/>
                <!-- 形状，圆柱 -->
                <geometry>
                    <cylinder radius="0.032" length="0.04"/>
                </geometry>
                <!-- 颜色 -->
                <material name="yellow">
                    <color rgba="1.0 1.0 0.0 0.8"/>
                </material>
            </visual>
        </link>

        <!-- continuous 关节绕 Y轴无限旋转，适用于主动轮。 -->
        <joint name="${wheel_name}_joint" type="continuous">
            <parent link="base_link"/>
            <child link="${wheel_name}_link"/>
            <origin xyz="${xyz}" rpy="0.0 0.0 0.0"/>
            <axis xyz="0.0 1.0 0.0"/>
        </joint>
    </xacro:macro>
    
</robot>

```



#### 6.6.2 支撑轮

> <xacro:macro name="caster_xacro" params="caster_name xyz"> 参数通过总装时，
>
>  <!-- 前后支撑球轮固定于机身，用于支撑和辅助行驶。 -->
>   <xacro:caster_xacro caster_name="front_wheel" xyz="0.08 0.0 -0.076" />
>   <xacro:caster_xacro caster_name="back_wheel" xyz="-0.08 0.0 -0.076" />

```xml
<?xml version="1.0"?>

<!-- FishBot 支撑球轮宏：生成固定在机身上的被动支撑球。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
    <!-- caster_name 区分前后支撑轮，xyz 为相对于机身的安装位置。 -->
    <xacro:macro name="caster_xacro" params="caster_name xyz">
        <link name="${caster_name}_link">
            <!-- 可视化属性 -->        
            <visual>
                <!-- 安装位置 -->
                <origin xyz="0.0 0.0 0.0" rpy="0.0 0.0 0.0"/>
                <!-- 形状：球体 -->
                <geometry>
                    <sphere radius="0.016"/>
                </geometry>
                <!-- 颜色 -->
                <material name="yellow">
                    <color rgba="1.0 1.0 0.0 0.8"/>
                </material>
            </visual>
        </link>

        <joint name="${caster_name}_joint" type="fixed">
            <parent link="base_link"/>
            <child link="${caster_name}_link"/>
            <origin xyz="${xyz}" rpy="0.0 0.0 0.0"/>
                
        </joint>        
    </xacro:macro>
    
</robot>

```



#### 6.6.3 总装

```xml
<?xml version="1.0"?>
<!-- FishBot 顶层模型：集中引入各部件，并通过宏完成整机组装。 -->
<robot xmlns:xacro="http://www.ros.org/wiki/xacro" name="fishbot">

  <!-- 引入机身宏定义。 -->
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/base.urdf.xacro"/>

  <!-- 引入传感器宏：IMU、相机和二维激光雷达。 -->
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/imu.urdf.xacro"/>
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/camera.urdf.xacro"/>
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/sensor/laser.urdf.xacro"/>
  <!-- 引入执行部件宏：主动轮和支撑球轮。 -->
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/actuator/wheel.urdf.xacro"/>
  <xacro:include filename="$(find fishbot_description)/urdf/fishbot/actuator/caster.urdf.xacro"/>

  <!-- xyz 均为相对于 base_link 的安装坐标。 -->
  <xacro:base_xacro length="0.12" radius="0.1" />
  <xacro:imu_xacro    xyz="0.0 0.0 0.02"/>
  <xacro:camera_xacro xyz="0.10 0.0 0.075"/>
  <xacro:laser_xacro  xyz="0.0 0.0 0.10"/>
  <!-- 左右主动轮：左右对称安装，continuous 关节允许无限旋转。 -->
  <xacro:wheel_xacro wheel_name="left_wheel" xyz="0.0 0.10 -0.06" />
  <xacro:wheel_xacro wheel_name="right_wheel" xyz="0.0 -0.10 -0.06" />
  <!-- 前后支撑球轮固定于机身，用于支撑和辅助行驶。 -->
  <xacro:caster_xacro caster_name="front_wheel" xyz="0.08 0.0 -0.076" />
  <xacro:caster_xacro caster_name="back_wheel" xyz="-0.08 0.0 -0.076" />
  
</robot>

```

### 6.7 调节：轮子贴合地面

如果不做调节，坐标系中为机器人本体中心，此时，显示机器人一部分在地面以下，在机器人本体中建立坐标系`base_footprint`

```xml
<!-- 地面投影参考系（无几何体），用于表示机器人在世界坐标中的位置 -->
<link name="base_footprint" />


<jonit>
    <parent link="base_footprint" />
    <child link="base_link" />
    <!-- 设置参考坐标 -->
    <origin xyz="0.0 0.0 ${length/2.0 + 0.032 - 0.001}" rpy="0.0 0.0 0.0"/>
</jonit>
```

### 6.8 碰撞属性

在 `ROS 2` 中，碰撞属性（`<collision>`）是 `URDF` 模型里 `<link>` 标签的一个可选子元素，用于定义该连杆在**碰撞检测和物理仿真**中所使用的几何形状（给机器算：占多大空间）。

它与 `<visual>`（视觉属性）分工不同：

- **`<visual>`**：决定机器人“看起来什么样”，用于 RViz 等界面显示，通常使用精细的 CAD 网格模型。
- **`<collision>`**：决定机器人“怎么碰”，用于运动规划中的碰撞检测或 Gazebo 等物理引擎的接触计算。为了降低计算量，它通常被简化为圆柱体、长方体等基本几何体，或面数极少的简化网格。

> 碰撞属性和可视化属性一致。

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
   <xacro:include filename="$(find fishbot_description)/urdf/fishbot/common_inertia.xacro" />
    <xacro:macro name="camera_xacro" params="xyz">
        <!-- ============相机模块================ -->
        <link name="camera_link">
            <!-- 可视化属性 -->
            <visual>
                <origin xyz="0 0 0.0" rpy="0 0 0" />
                <geometry>
                    <box size="0.02 0.10 0.02" />
                </geometry>
                <material name="black">
                    <color rgba="0.0 0.0 0.0 0.8"/>
                </material>
            </visual>
            <!-- 碰撞属性 -->
            <collision>
                <origin xyz="0 0 0.0" rpy="0 0 0" />
                <geometry>
                    <box size="0.02 0.10 0.02" />
                </geometry>
                <material name="black">
                    <color rgba="0.0 0.0 0.0 0.8"/>
                </material>
            </collision>
            <!-- 质量属性 -->
            <xacro:box_inertia m="0.01" w="0.02" h="0.10" d="0.02" />
        </link>
        
        <!-- camera optical连接 -->
        <link name="camera_optical_link"></link>
        <joint name="camera_optical_joint" type="fixed">
            <parent link="camera_link" />
            <child link="camera_optical_link" />
            <origin xyz="0 0 0" rpy="${-pi/2} 0 ${-pi/2}" />
        </joint>

        <!-- camera 连接-->
        <joint name="camera_joint" type="fixed">
            <parent link="base_link" />
            <child link="camera_link" />
            <origin xyz="${xyz}" />
        </joint>
    </xacro:macro>

</robot>

```

### 6.9 质量属性和惯性

在 ROS 2 中，质量属性与惯性属性统一由 `<link>` 下的 `<inertial>` 标签描述，用于告诉物理引擎（如 Gazebo）该连杆的质量、质心位置以及抵抗旋转的能力。

`<inertial>` 包含三个子元素：

- **`<mass>`**：连杆**质量**，单位千克（kg）。
- **`<origin>`**：质心坐标系相对于连杆坐标系的位置（`xyz`）和姿态（`rpy`）。如果省略，默认质心就在连杆原点，且无旋转。
- **`<inertia>`**：围绕质心的 3×3 对称**惯性**张量。由于对称，只需指定 6 个独立分量：`ixx`、`ixy`、`ixz`、`iyy`、`iyz`、`izz`，单位 kg·m²。

> common_inertia.xacro 增加公共：球体、方型、圆柱体**惯性参数**计算宏。

![image-20261227204323612](assets/image-20261227204323612.png)

+ 长方体（质量 *m*，X 向宽 *w*，Y 向深 *d*，Z 向高 h*）

$$
I_{xx} = \frac{m}{12}\left(h^2 + d^2\right) 
\\
I_{yy} = \frac{m}{12}\left(w^2 + d^2\right)
\\
I_{zz} = \frac{m}{12}\left(w^2 + h^2\right)
\\
I_{xy} = I_{xz} = I_{yz} = 0
$$

+ 圆柱体（质量 m*，半径 *r*，高 *h*，中心轴沿 Z）

$$
I_{xx} = I_{yy} = \frac{m}{12}\left(3r^2 + h^2\right)
\\
I_{zz} = \frac{m}{2}r^2
\\
I_{xy} = I_{xz} = I_{yz} = 0
$$

+ 球体（质量 *m*，半径 *r*）

$$
I_{xx} = I_{yy} = I_{zz} = \frac{2}{5}mr^2 
\\
I_{xy} = I_{xz} = I_{yz} = 0
$$



```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://ros.org/wiki/xacro">
    <xacro:macro name="box_inertia" params="m w h d">
        <inertial>
            <mass value="${m}" />
            <inertia ixx="${(m/12) * (h*h + d*d)}" ixy="0.0" ixz="0.0" iyy="${(m/12) * (w*w + d*d)}" iyz="0.0" izz="${(m/12) * (w*w + h*h)}" />
        </inertial>
    </xacro:macro>

    <xacro:macro name="cylinder_inertia" params="m r h">
        <inertial>
            <mass value="${m}" />
            <inertia ixx="${(m/12) * (3*r*r + h*h)}" ixy="0" ixz="0" iyy="${(m/12) * (3*r*r + h*h)}" iyz="0" izz="${(m/2) * (r*r)}" />
        </inertial>
    </xacro:macro>

    <xacro:macro name="sphere_inertia" params="m r">
        <inertial>
            <mass value="${m}" />
            <inertia ixx="${(2/5) * m * (r*r)}" ixy="0.0" ixz="0.0" iyy="${(2/5) * m * (r*r)}" iyz="0.0" izz="${(2/5) * m * (r*r)}" />
        </inertial>
    </xacro:macro>

</robot>

```



### 6.10 gazebo构建世界

```bash
# 安装gazebo
sudo apt install gazebo
cd ~
# 默认路径下
mkdir -p ~/.gazebo
cd ~/.gazebo
# 下载公开gazebo模型
git clone https://gitee.com/fishros/gazebo_models
# 修改为gazebo默认文件名
mv gazebo_models models
cd ~/.gazebo/models
# 删除.git 避免默认识别
rm -rf .git
# 切换到功能包中，创建world文件夹
cd fishbot_description
mkdir world
```



### 6.11 gazebo加载机器人模型

gazebo使用的是sdf格式，机器人建模使用的是urdf，所以想要在gazebo中显示机器人模型，需要将urdf转换为sdf，ros2提供了转换功能包。

```bash
sudo apt install ros-$ROS_DISTRO-gazebo-ros-pkgs
```

通过launch文件启动

```python
import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os
import launch_ros.parameter_descriptions


def generate_launch_description():
    # 获取功能包 share 路径
    urdf_packge_path = get_package_share_directory('fishbot_description')
    defualt_xacro_path = os.path.join(
        urdf_packge_path, 'urdf', 'fishbot', 'fishbot.urdf.xacro')
    defualt_gzebo_world_path = os.path.join(
        urdf_packge_path, 'world', 'custom_room.world')

    # 声明模型路径参数，方便用 model:= 覆盖
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
        name='model',
        default_value=str(defualt_xacro_path),
        description='加载的模型文件路径'
    )

    # xacro 展开成 URDF 字符串，封装成参数值
    substitutions_command_result = launch.substitutions.Command(
        ['xacro ', launch.substitutions.LaunchConfiguration('model')])
    robot_description_value = launch_ros.parameter_descriptions.ParameterValue(
        substitutions_command_result, value_type=str)

    # 1. robot_state_publisher：发布 /robot_description 与 TF
    action_robot_state_publisher = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description_value}]
    )

    # 2. 启动 Gazebo，加载 6.4.1 构建好的世界
    action_launch_gazebo = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            [get_package_share_directory('gazebo_ros'), '/launch', '/gazebo.launch.py']
        ),
        launch_arguments=[('world', defualt_gzebo_world_path), ('verbose', 'true')]
    )

    # 3. 从话题把机器人模型生成到 Gazebo
    action_spawn_entity = launch_ros.actions.Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', '/robot_description', '-entity', 'fishbot']
    )

    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        action_robot_state_publisher,
        action_launch_gazebo,
        action_spawn_entity,
    ])

```





