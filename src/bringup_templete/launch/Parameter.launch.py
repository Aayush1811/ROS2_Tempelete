import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    config_file = os.path.join(
        get_package_share_directory('bringup_templete'),
        'config',
        'params.yaml',
    )

    ''' 
    or

    Shared_package = get_package_share_directory('bringup_templete')
    config_file = os.path.join(Shared_package, 'config', 'params.yaml')


    '''

    renamed_topic_node = Node(
        package='my_template_pkg',
        executable='parameter_node',
        name='parameter_node',
        output='screen',
        parameters=[config_file]
        
    )

    return LaunchDescription([
        renamed_topic_node,
    ])






'''

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    Shared_package = get_package_share_directory('bringup_templete')
    config_file = os.path.join(Shared_package, 'config', 'params.yaml')

    param_node = Node(
        package='my_template_pkg',
        executable='parameter_node',
        name='parameter_node',
        output='screen',
        parameters=[config_file],
    )

    return LaunchDescription([
        param_node,
    ])


'''