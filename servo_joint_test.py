# 아두이노 조이스틱 붙이기 전 가상 시뮬 테스트
import sys
import time

import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from control_msgs.msg import JointJog


class ServoJointTest(Node):
    def __init__(self):
        super().__init__(
            'servo_joint_test',
            parameter_overrides=[
                Parameter('use_sim_time', Parameter.Type.BOOL, True)
            ]
        )

        self.pub = self.create_publisher(
            JointJog,
            '/servo_node/delta_joint_cmds',
            10
        )

    def publish_joint_velocity(self, velocity):
        msg = JointJog()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link'

        msg.joint_names = ['joint1']
        msg.velocities = [velocity]

        # JointJog의 duration은 float64 seconds
        msg.duration = 0.1

        self.pub.publish(msg)


def main():
    velocity = 0.2

    if len(sys.argv) >= 2:
        velocity = float(sys.argv[1])

    rclpy.init()
    node = ServoJointTest()

    node.get_logger().info(f'joint1 velocity command: {velocity}')

    # publisher 연결 대기
    for _ in range(10):
        rclpy.spin_once(node, timeout_sec=0.1)

    start = time.time()

    # 2초 동안 joint1을 움직임
    while time.time() - start < 2.0:
        node.publish_joint_velocity(velocity)
        rclpy.spin_once(node, timeout_sec=0.05)
        time.sleep(0.05)

    # 정지 명령
    for _ in range(10):
        node.publish_joint_velocity(0.0)
        rclpy.spin_once(node, timeout_sec=0.05)
        time.sleep(0.05)

    node.get_logger().info('stop command sent')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()