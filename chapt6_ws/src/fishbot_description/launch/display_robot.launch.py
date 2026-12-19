import os
import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # 获取功能包安装后位于 install/share 下的资源目录。
    # 后续配置文件和 URDF 路径都基于该目录构造。
    urdf_package_path = get_package_share_directory('fishbot_description')

    # 拼接默认模型文件和 RViz 配置文件的绝路径。
    # 第一行保留为示例：可切换为简单的 first_robot 模型。
    # default_urdf_path = os.path.join(
    #     urdf_package_path, 'urdf', 'first_robot.xacro')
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
    #    robot_state_publisher 需要的是“URDF 内容”，不是文件路径
    
    # substitutions_command_result = launch.substitutions.Command(
    #     ['cat ', launch.substitutions.LaunchConfiguration('model')])
    # robot_description_value = launch_ros.parameter_descriptions.ParameterValue(
    #     substitutions_command_result, value_type=str)
    
    # ★关键改动：['cat ', ...]  →  ['xacro ', ...]
    # 注意 'xacro ' 后面必须带一个空格，否则命令名和路径会粘连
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
