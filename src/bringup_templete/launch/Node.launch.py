import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    param_node = Node(
        package='my_template_pkg',
        executable='parameter_node',
    )

    return LaunchDescription([
        param_node
    ])



'''

def generate_launch_description():

    ld = LaunchDescription()

    param_node = Node(
        package='my_template_pkg',
        executable='parameter_node',
    )

    ld.add_action(param_node)

    return ld


'''