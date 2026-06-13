import rclpy
from rclpy.node import Node
from functools import partial
from example_interfaces.srv import AddTwoInts

class My_Client_Class(Node):
    
    def __init__(self):
        super().__init__("Client_Node_Name")
        self.get_logger().info("This node has been started...")
        self.client = self.create_client(AddTwoInts, "Service_Name")
        
        
    def Client_Callback_Function(self, a, b):
        
        while not self.client.wait_for_service(1.0):
            self.get_logger().info("Waiting for the server....")
        
        request = AddTwoInts.Request()
        request.a = a
        request.b = b
        
        future = self.client.call_async(request)
        future.add_done_callback(self.Done_Callback)
        
    def Done_Callback(self, future):
        responce = future.result()
        self.get_logger().info(f"The responce is: {responce.sum}")

def main(args=None):
    
    rclpy.init(args=args)
    node = My_Client_Class()
    node.Client_Callback_Function(5,7)
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
    
    