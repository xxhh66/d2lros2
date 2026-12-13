from .person_node import PersonNode
import rclpy
from rclpy.node import Node
class WriterNode(PersonNode):
    def __init__(self,node_name:str,name_value:str,age_value:int,book:str)->None:
        print("WriterNode __init__")
        super().__init__(node_name,name_value,age_value)
        self.book = book

def main():
    rclpy.init()
    node = WriterNode("writer_node","法外狂徒张三",18,"西游记")
    node.eat("麻辣烫+1")
    rclpy.spin(node)
    rclpy.shutdown(node)