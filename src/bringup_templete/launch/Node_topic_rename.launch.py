from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    renamed_topic_node = Node(
        package='my_template_pkg',
        executable='Node_Topic_Name', 
        name='custom_publisher_node',
        output='screen',
        remappings=[('Topic_Name', 'custom_topic_name'),]
    )

    return LaunchDescription([
        renamed_topic_node,
    ])