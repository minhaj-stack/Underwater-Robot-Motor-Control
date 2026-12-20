import sys
import tty
import termios
import select
import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist


class KeyboardControl(Node):

    def __init__(self):

        super().__init__('keyboard_control')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.x = 0.0
        self.z = 0.0
        self.yaw = 0.0

    def publish_velocity(self):

        msg = Twist()

        msg.linear.x = self.x
        msg.linear.z = self.z
        msg.angular.z = self.yaw

        self.publisher.publish(msg)

    def run(self):

        print("\n================================")
        print(" UNDERWATER ROBOT CONTROLLER")
        print("================================")
        print(" W : Move Forward")
        print(" S : Move Backward")
        print(" A : Turn Left")
        print(" D : Turn Right")
        print(" T : Move Up")
        print(" B : Move Down")
        print(" SPACE : Stop All Motors")
        print(" CTRL+C : Exit")
        print("================================")

        old_settings = termios.tcgetattr(sys.stdin)

        try:

            tty.setcbreak(sys.stdin.fileno())

            while rclpy.ok():

                ready, _, _ = select.select(
                    [sys.stdin],
                    [],
                    [],
                    0.1
                )

                if ready:

                    key = sys.stdin.read(1).lower()

                    # Reset all axes before a new command
                    self.x = 0.0
                    self.z = 0.0
                    self.yaw = 0.0

                    if key == 'w':
                        self.x = 1.0
                        print("Moving Forward")

                    elif key == 's':
                        self.x = -1.0
                        print("Moving Backward")

                    elif key == 'a':
                        self.yaw = 1.0
                        print("Turning Left")

                    elif key == 'd':
                        self.yaw = -1.0
                        print("Turning Right")

                    elif key == 't':
                        self.z = 1.0
                        print("Moving Up")

                    elif key == 'b':
                        self.z = -1.0
                        print("Moving Down")

                    elif key == ' ':
                        print("ALL MOTORS STOPPED")

                    elif key == '\x03':
                        break

                # Continuously publish the active command
                self.publish_velocity()

                rclpy.spin_once(
                    self,
                    timeout_sec=0.0
                )

        finally:

            self.x = 0.0
            self.z = 0.0
            self.yaw = 0.0

            self.publish_velocity()

            termios.tcsetattr(
                sys.stdin,
                termios.TCSADRAIN,
                old_settings
            )


def main(args=None):

    rclpy.init(args=args)

    node = KeyboardControl()

    try:
        node.run()

    except KeyboardInterrupt:
        pass

    finally:

        node.x = 0.0
        node.z = 0.0
        node.yaw = 0.0

        node.publish_velocity()

        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()