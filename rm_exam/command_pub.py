import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class CommandPub(Node):

    def __init__(self):
        super().__init__('command_pub')

        self.publisher = self.create_publisher(
            String,
            '/command',
            10
        )   # 创建 String 类型的发布者，向 /command 话题发布消息，队列深度为10

        self.commands = [
            'backup',
            'stop',
            'backup',
            'bad',
            'report'
        ]  #设置循环发布的指令序列

        self.index = 0

        self.get_logger().info('发布者启动成功')    # 创建节点后只打印一次启动成功提示

        self.timer = self.create_timer(
            1.0,
            self.publish_command
        )  #创建1秒定时器，每隔1秒调用一次 pub

    def publish_command(self):

        command = self.commands[self.index]   # 根据当前索引获取要发布的指令

        msg = String()
        msg.data = command

        self.publisher.publish(msg)  # 将指令消息发布到 com话题
        self.get_logger().info(
            '发布指令: %s' % command
        )

        self.index += 1   # 指向下一条指令

        if self.index >= len(self.commands):   #到序列末将索引归零，循环发布
            self.index = 0


def main(args=None):

    rclpy.init(args=args)

    node = CommandPub()

    rclpy.spin(node)     # 保持节点运行，让定时器持续执行

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
