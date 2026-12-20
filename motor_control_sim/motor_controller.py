import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64MultiArray


class MotorController(Node):

    def __init__(self):
        super().__init__('motor_controller')

        # Motor configuration
        self.max_rpm = 100.0
        self.acceleration_rate = 200.0
        self.dt = 0.1

        # Velocity commands
        self.linear_x = 0.0
        self.linear_z = 0.0
        self.angular_z = 0.0

        # Motor RPM values
        self.current_rpm = [0.0] * 6
        self.target_rpm = [0.0] * 6

        self.last_command_time = time.monotonic()

        # Subscribe to keyboard velocity commands
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.velocity_callback,
            10
        )

        # Publish six motor RPM values
        self.rpm_publisher = self.create_publisher(
            Float64MultiArray,
            '/motor_rpm',
            10
        )

        # Motor simulation timer
        self.timer = self.create_timer(
            self.dt,
            self.update_motors
        )

        self.get_logger().info(
            'UNDERWATER ROBOT MOTOR SIMULATOR STARTED'
        )

    def limit_rpm(self, value):
        return max(-self.max_rpm, min(self.max_rpm, value))

    def velocity_callback(self, msg):

        self.linear_x = msg.linear.x
        self.linear_z = msg.linear.z
        self.angular_z = msg.angular.z

        self.last_command_time = time.monotonic()

    def update_motors(self):

        # Stop if commands are not received
        if time.monotonic() - self.last_command_time > 1.0:

            self.linear_x = 0.0
            self.linear_z = 0.0
            self.angular_z = 0.0

        # Calculate target RPM
        left_rpm = self.limit_rpm(
            (self.linear_x - self.angular_z) * self.max_rpm
        )

        right_rpm = self.limit_rpm(
            (self.linear_x + self.angular_z) * self.max_rpm
        )

        vertical_rpm = self.limit_rpm(
            self.linear_z * self.max_rpm
        )

        self.target_rpm = [
            left_rpm,       # FL
            right_rpm,      # FR
            left_rpm,       # RL
            right_rpm,      # RR
            vertical_rpm,   # VL
            vertical_rpm    # VR
        ]

        # Simulate gradual acceleration/deceleration
        max_change = self.acceleration_rate * self.dt

        for i in range(6):

            difference = (
                self.target_rpm[i] - self.current_rpm[i]
            )

            if abs(difference) <= max_change:
                self.current_rpm[i] = self.target_rpm[i]

            elif difference > 0:
                self.current_rpm[i] += max_change

            else:
                self.current_rpm[i] -= max_change

        # Publish telemetry
        rpm_msg = Float64MultiArray()
        rpm_msg.data = self.current_rpm.copy()

        self.rpm_publisher.publish(rpm_msg)

        # Display motor RPM
        self.get_logger().info(
            f'FL: {self.current_rpm[0]:.2f} RPM | '
            f'FR: {self.current_rpm[1]:.2f} RPM | '
            f'RL: {self.current_rpm[2]:.2f} RPM | '
            f'RR: {self.current_rpm[3]:.2f} RPM | '
            f'VL: {self.current_rpm[4]:.2f} RPM | '
            f'VR: {self.current_rpm[5]:.2f} RPM'
        )


def main(args=None):

    rclpy.init(args=args)

    node = MotorController()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()