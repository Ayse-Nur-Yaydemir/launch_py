import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__('daire_param')

        self.declare_parameter('kt1_linear_x', 1.0)
        self.declare_parameter('kt1_angular_z', 0.5)
        self.declare_parameter('kt2_linear_x', 1.5)
        self.declare_parameter('kt2_angular_z', 0.8)

        self.pub_kt1 = self.create_publisher(
            Twist, '/kt1/turtle1/cmd_vel', 10)
        self.pub_kt2 = self.create_publisher(
            Twist, '/kt2/turtle1/cmd_vel', 10)

        self.create_timer(0.1, self.tick)

    def tick(self):
        msg_kt1 = Twist()
        msg_kt1.linear.x = float(self.get_parameter('kt1_linear_x').value)
        msg_kt1.angular.z = float(self.get_parameter('kt1_angular_z').value)
        self.pub_kt1.publish(msg_kt1)

        msg_kt2 = Twist()
        msg_kt2.linear.x = float(self.get_parameter('kt2_linear_x').value)
        msg_kt2.angular.z = float(self.get_parameter('kt2_angular_z').value)
        self.pub_kt2.publish(msg_kt2)


def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(DaireParam())
    rclpy.shutdown()


if __name__ == '__main__':
    main()
