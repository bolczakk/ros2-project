import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped

import cv2
import numpy as np
import time


class ClickControl(Node):

    def __init__(self):
        super().__init__('click_control')

        self.publisher = self.create_publisher(
            TwistStamped, '/cmd_vel', 10
        )

        self.width = 640
        self.height = 480
        self.speed = 0.0
        self.move_until = 0.0

        self.window_name = 'Robot Interface'

        cv2.namedWindow(self.window_name)
        cv2.setMouseCallback(
            self.window_name, self.mouse_callback
        )

        self.timer = self.create_timer(0.1, self.update)

        self.get_logger().info('Click Control started')

    def mouse_callback(self, event, x, y, flags, param):

        if event == cv2.EVENT_LBUTTONDOWN:

            if y < self.height // 2:
                self.speed = 0.2
                self.get_logger().info('Forward')

            else:
                self.speed = -0.2
                self.get_logger().info('Backward')

            self.move_until = time.monotonic() + 1.0

        elif event == cv2.EVENT_RBUTTONDOWN:
            self.speed = 0.0

    def update(self):

        if time.monotonic() >= self.move_until:
            self.speed = 0.0

        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.twist.linear.x = self.speed

        self.publisher.publish(msg)

        image = np.zeros(
            (self.height, self.width, 3),
            dtype=np.uint8
        )

        image[:self.height // 2] = (40, 100, 40)
        image[self.height // 2:] = (40, 40, 100)

        cv2.line(
            image,
            (0, self.height // 2),
            (self.width, self.height // 2),
            (255, 255, 255),
            2
        )

        cv2.putText(
            image, 'FORWARD', (210, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 255), 2
        )

        cv2.putText(
            image, 'BACKWARD', (200, 370),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 255), 2
        )

        cv2.imshow(self.window_name, image)
        cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    node = ClickControl()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.publisher.publish(TwistStamped())

        cv2.destroyAllWindows()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

