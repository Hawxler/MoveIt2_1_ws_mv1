# 다중 waypoint trajectory
# Moveit 경로 설정 모사해보기
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint


class ArmTrajClient(Node):
    def __init__(self):
        super().__init__('arm_traj_client2')

        self.action_client = ActionClient(
            self,
            FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )

        self.joint_names = [
            'joint1',
            'joint2',
            'joint3',
            'joint4',
            'joint5',
            'joint6'
        ]

        self.done = False

    def send_goal(self):
        goal_msg = FollowJointTrajectory.Goal()

        goal_msg.trajectory.joint_names = self.joint_names

        # 첫 번째 목표 자세
        point1 = JointTrajectoryPoint()
        point1.positions = [
            0.0,    # joint1
            -0.4,   # joint2
            0.7,    # joint3
            0.0,    # joint4
            0.5,    # joint5
            0.0     # joint6
        ]
        point1.time_from_start.sec = 2
        point1.time_from_start.nanosec = 0

        # 두 번째 목표 자세
        point2 = JointTrajectoryPoint()
        point2.positions = [
            0.4,    # joint1
            -0.3,   # joint2
            0.5,    # joint3
            0.0,    # joint4
            0.4,    # joint5
            0.0     # joint6
        ]
        point2.time_from_start.sec = 5
        point2.time_from_start.nanosec = 0

        # 세 번째 목표 자세: home
        point3 = JointTrajectoryPoint()
        point3.positions = [
            0.0,    # joint1
            0.0,    # joint2
            0.0,    # joint3
            0.0,    # joint4
            0.0,    # joint5
            0.0     # joint6
        ]
        point3.time_from_start.sec = 8
        point3.time_from_start.nanosec = 0

        goal_msg.trajectory.points.append(point1)
        goal_msg.trajectory.points.append(point2)
        goal_msg.trajectory.points.append(point3)

        self.get_logger().info('/arm_controller/follow_joint_trajectory 기다리는 중...')

        if not self.action_client.wait_for_server(timeout_sec=5.0):
            self.get_logger().error('Action server를 찾지 못했습니다.')
            self.done = True
            return

        self.get_logger().info('트래젝토리 Goal 전송 중...')
        self.get_logger().info(f'joint_names: {self.joint_names}')
        self.get_logger().info('point1: [0.0, -0.4, 0.7, 0.0, 0.5, 0.0] at 2 sec')
        self.get_logger().info('point2: [0.4, -0.3, 0.5, 0.0, 0.4, 0.0] at 5 sec')
        self.get_logger().info('point3: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] at 8 sec')

        future = self.action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )

        future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('Goal 거절됨')
            self.done = True
            return

        self.get_logger().info('Goal 수락됨')

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback

        actual = feedback.actual.positions
        desired = feedback.desired.positions
        error = feedback.error.positions

        if actual:
            actual_round = [round(x, 3) for x in actual]
            self.get_logger().info(f'현재 actual positions: {actual_round}')

        if desired:
            desired_round = [round(x, 3) for x in desired]
            self.get_logger().info(f'현재 desired positions: {desired_round}')

        if error:
            error_round = [round(x, 3) for x in error]
            self.get_logger().info(f'현재 position error: {error_round}')

    def result_callback(self, future):
        result_response = future.result()
        status = result_response.status
        result = result_response.result

        self.get_logger().info('----- 최종 결과 -----')
        self.get_logger().info(f'Action status: {status}')
        self.get_logger().info(f'Result error_code: {result.error_code}')
        self.get_logger().info(f'Result error_string: {result.error_string}')

        if result.error_code == 0:
            self.get_logger().info('트래젝토리 실행 성공')
        else:
            self.get_logger().warn('트래젝토리 실행 실패')

        self.done = True


def main(args=None):
    rclpy.init(args=args)

    node = ArmTrajClient()
    node.send_goal()

    while rclpy.ok() and not node.done:
        rclpy.spin_once(node, timeout_sec=0.1)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()