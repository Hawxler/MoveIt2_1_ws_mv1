# 테스트 코드: 단일 waypoint trajectory를 잡아주고 코딩으로 로봇암 움직여보기
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

class ArmTrajClient(Node):
    def __init__(self):
        super().__init__('arm_traj_client1')

        self.action_client = ActionClient(
            self,
            FollowJointTrajectory,
            '/arm_controller/follow_joint_trajectory'
        )

    def send_goal(self):
        goal_msg = FollowJointTrajectory.Goal()

        goal_msg.trajectory.joint_names = [
            'joint1',
            'joint2',
            'joint3',
            'joint4',
            'joint5',
            'joint6'
        ]

        point = JointTrajectoryPoint()
        point.positions = [0.0, -0.6, 1.0, 0.0, 0.7, 0.0]
        point.time_from_start.sec = 3
        point.time_from_start.nanosec = 0

        goal_msg.trajectory.points.append(point)

        self.get_logger().info("/arm_controller/follow_joint_trajectory 기다리는 중...")
        self.action_client.wait_for_server()

        self.get_logger().info("트래젝토리 Goal 전송 중...")
        future = self.action_client.send_goal_async(goal_msg)
        future.add_done_callback(self.goal_response_callback)
    
    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            rclpy.shutdown()
            return

        self.get_logger().info("Goal 수락됨")
        
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result = future.result().result

        self.get_logger().info(f"최종 Result 에러 코드: {result.error_code}")
        self.get_logger().info(f"최종 result error_string: {result.error_string}")
        
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)

    node1 = ArmTrajClient()
    node1.send_goal()

    rclpy.spin(node1)

if __name__ == '__main__':
    main()