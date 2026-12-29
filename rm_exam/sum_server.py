#客户端发送两个整数 a、b → 服务端接收 → 计算 a+b → 把结果返回给客户端
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts  #ROS 2 自带的服务接口，传递两个整数并返回它们的和


class SumServer(Node):

    def __init__(self):
        super().__init__('sum_server')  #节点名称叫 sum_server

        self.service = self.create_service(
            AddTwoInts,
            '/add_two_ints_srv',
            self.sum_callback   #当客户端向 /add发送 Add类型的请求时，服务端就会自动执行 sum
        )

        self.get_logger().info('求和服务启动成功')

    def sum_callback(self, request, response):

        a = request.a
        b = request.b

        self.get_logger().info(
            '收到请求: a=%d, b=%d' % (a, b)
        )

        response.sum = a + b

        self.get_logger().info(
            '返回结果: %d' % response.sum
        )

        return response  #把填写好的响应对象返回给 ROS 2，ROS 2 再把结果传回客户端


def main(args=None):

    rclpy.init(args=args)

    node = SumServer()

    rclpy.spin(node)  #节点持续运行，等待客户端请求

    node.destroy_node()
    rclpy.shutdown()  #程序退出时，销毁节点并关闭 ROS 2 环境，释放资源


if __name__ == '__main__':
    main()

