import rclpy
from rclpy.node import Node

class My_Node_Class(Node):
    
    def __init__(self):
        
        super().__init__("Node_Name")
        self.get_logger().info("This node has started")
    

def main(args=None):
    
    rclpy.init(args=args)
    node = My_Node_Class()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
    