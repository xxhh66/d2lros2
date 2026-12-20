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
