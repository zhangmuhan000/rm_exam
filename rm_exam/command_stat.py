import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from example_interfaces.srv import AddTwoInts


class CommandStat(Node):

    def __init__(self):
        super().__init__('command_stat')

        self.backup_count = 0
        self.stop_count = 0

        self.subscription = self.create_subscription(
            String,
            '/command',
            self.command_callback,
            10
        )

        self.client = self.create_client(  ## 创建求和服务客户端
            AddTwoInts,
            '/add_two_ints_srv'
        )


    def command_callback(self, msg):

        command = msg.data

        if command == 'backup':

            self.backup_count += 1

            speed = -0.2

            self.get_logger().info(
                '指令: %s, 速度: %.1f, 后退次数: %d, 停止次数: %d'
                % (
                    command,
                    speed,
                    self.backup_count,
                    self.stop_count
                )
            )

 
        elif command == 'stop':

            self.stop_count += 1

            speed = 0.0

            self.get_logger().info(
                '指令: %s, 速度: %.1f, 后退次数: %d, 停止次数: %d'
                % (
                    command,
                    speed,
                    self.backup_count,
                    self.stop_count
                )
            )

        elif command == 'report':

            self.get_logger().info('收到 report 指令')

            if not self.client.wait_for_service(timeout_sec=0.1):  # 检查,最多等待0.1秒

                self.get_logger().warning('等待服务上线')

                return

            request = AddTwoInts.Request()      # 创建请求对象

            request.a = self.backup_count   # 将当前计数填入请求
            request.b = self.stop_count

            self.get_logger().info(
                '发送请求: a=%d, b=%d'
                % (request.a, request.b)
            )

            future = self.client.call_async(request)  # 异步发送请求，并注册完成回调

            future.add_done_callback(self.response_callback)

        else:

            self.get_logger().warning(
                '收到未知指令: %s' % command
            )

    def response_callback(self, future):

        try:

            response = future.result()

            self.get_logger().info(     # 打印
                '收到服务响应: sum=%d' % response.sum
            )

        except Exception as e:

            self.get_logger().error(
                '服务调用失败: %s' % str(e)
            )


def main(args=None):

    rclpy.init(args=args)

    node = CommandStat()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
