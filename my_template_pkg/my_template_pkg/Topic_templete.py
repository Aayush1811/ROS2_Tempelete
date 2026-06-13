import rclpy
from rclpy.node import Node
from example_interfaces.msg import String

class My_Topic_Class(Node):
    
    def __init__(self):
        super().__init__("Node_Topic_Name")
        self.get_logger().info("This node has been started")
        self.pub = self.create_publisher(String, "Topic_Name", 10)
        self.timer = self.create_timer(0.5, self.Publisher_Callback_Function)
        
    def Publisher_Callback_Function(self):
        msg = String()
        msg.data = "data is publishing......"
        self.pub.publish(msg)
        
def main(args=None):
    rclpy.init(args=args)
    node = My_Topic_Class()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
    

    