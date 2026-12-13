import rclpy
from rclpy.node import Node

def HelloNode():
    # 调用rclpy初始化函数
    rclpy.init()
    node  = Node("HelloNode")
    node.get_logger().info("Hello Python Node ~~~")
    rclpy.spin(node=node)
    rclpy.shutdown()

    