import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class My_Service_Class(Node):
    
    def __init__(self):
        super().__init__("Node_Service_Name")
        self.get_logger().info("This Node has been started.")
        self.server = self.create_service(AddTwoInts, "Service_Name", self.Service_Callback_Function)
        
    def Service_Callback_Function(self, req:AddTwoInts.Request, res:AddTwoInts.Response):
        self.answer = req.a + req.b
        res.sum = self.answer
        self.get_logger().info(f'{req.a} + {req.b} = {res.sum} ...')
        return res
        
def main(args=None):
    rclpy.init(args=args)
    node = My_Service_Class()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == "__main__":
    main()
    
