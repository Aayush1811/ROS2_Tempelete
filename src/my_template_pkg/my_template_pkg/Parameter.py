import rclpy
from rclpy.node import Node

class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')

        # 1. Declare parameters with default values
        # The data type (string, int, float, bool, list) is automatically inferred from the default value.
        self.declare_parameter('robot_name', 'turtlebot')
        self.declare_parameter('max_speed', 1.5)
        self.declare_parameter('use_lidar', True)

        # 2. Retrieve the parameter values
        robot_name = self.get_parameter('robot_name').value
        max_speed = self.get_parameter('max_speed').value
        use_lidar = self.get_parameter('use_lidar').value

        # 3. Log the values to verify
        self.get_logger().info(f'Robot Name: {robot_name}')
        self.get_logger().info(f'Max Speed: {max_speed}')
        self.get_logger().info(f'Use Lidar: {use_lidar}')

        # Optional: Periodically read a parameter (useful if changed at runtime via CLI)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        current_speed = self.get_parameter('max_speed').value
        self.get_logger().info(f'Current Max Speed: {current_speed}')

def main(args=None):
    rclpy.init(args=args)
    node = ParameterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()