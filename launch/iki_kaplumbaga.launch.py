import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory('launch_py')
    yaml_path = os.path.join(pkg_share, 'config', 'kaplumbagalar.yaml')

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.0',
        description='kt1 kaplumbagasi icin lineer hiz (kt1_linear_x)'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.5',
        description='kt2 kaplumbagasi icin lineer hiz (kt2_linear_x)'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    turtlesim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim_kt1',
        output='screen'
    )

    turtlesim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim_kt2',
        output='screen'
    )

    daire_param_node = Node(
        package='launch_py',
        executable='daire_param',
        name='daire_param',
        parameters=[
            yaml_path,
            {
                'kt1_linear_x': hiz1,
                'kt2_linear_x': hiz2,
            }
        ],
        output='screen'
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        turtlesim_kt1,
        turtlesim_kt2,
        daire_param_node,
    ])
