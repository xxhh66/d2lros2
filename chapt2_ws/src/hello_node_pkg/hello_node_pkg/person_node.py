import rclpy
from rclpy.node import Node

class PersonNode(Node):
    def __init__(self,node_name:str,name_value:str,age_value:int)->None:
        print("PersonNode __init__")
        super().__init__(node_name)
        self.name = name_value
        self.age = age_value

    def eat(self,food_name:str):
        """方法：吃东西

        Args:
            food_name : 食物名字
        """
        self.get_logger().info(f"{self.name} ,{self.age}岁，爱吃 {food_name}。")

def main():
    rclpy.init()
    node = PersonNode("person_node","法外狂徒张三",18)
    node.eat("麻辣烫")
    rclpy.spin(node)
    rclpy.shutdown(node)