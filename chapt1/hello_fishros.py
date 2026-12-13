# 导入rclpy库，如果Vscode显示红色的波浪线也没关系
# 我们只是把VsCode当记事本而已，谁会在意记事本对代码的看法呢，不是吗？
import rclpy
from rclpy.node import Node
def main():
    # 调用rclcpp的初始化函数
    rclpy.init() 
    # 创建节点
    node = Node("python_node")
    node.get_logger().info("你好Python节点")
    # 调用rclcpp的循环运行我们创建的second_node节点
    rclpy.spin(node=node)
    rclpy.shutdown()

if __name__ =="__main__":
    main()

