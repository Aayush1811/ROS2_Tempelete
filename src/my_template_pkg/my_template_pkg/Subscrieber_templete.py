import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class My_Subscriber_class(Node):
    def __init__(self):
        super().__init__("Node_Subscrieber_Name")
        self.get_logger().info("This node has been started.")
        self.sub = self.create_subscription(String, "Topic_Name", self.Publisher_callback_function, 10)
        
    def Publisher_callback_function(self, msg: String):
        self.Value = msg.data
        self.get_logger().info(f'The published data is: {self.Value}')
        
def main(args=None):
    rclpy.init(args=args)
    node = My_Subscriber_class()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
    
  