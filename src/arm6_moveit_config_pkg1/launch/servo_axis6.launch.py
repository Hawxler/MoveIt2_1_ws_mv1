import os
import yaml

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def load_file(package_name, file_path):
    package_path = get_package_share_directory(package_name)
    absolute_file_path = os.path.join(package_path, file_path)

    try:
        with open(absolute_file_path, 'r') as file:
            return file.read()
    except EnvironmentError:
        return None


def load_yaml(package_name, file_path):
    package_path = get_package_share_directory(package_name)
    absolute_file_path = os.path.join(package_path, file_path)

    try:
        with open(absolute_file_path, 'r') as file:
            return yaml.safe_load(file)
    except EnvironmentError:
        return None


def generate_launch_description():
    # Servo / MoveIt 계산용 robot_description
    # Gazebo용 xacro가 아니라 원래 URDF를 사용한다.
    robot_description = {
        'robot_description': load_file(
            'arm6_desc_pkg1',
            'urdf/axis6_gripper1.urdf'
        )
    }

    # MoveIt SRDF: arm group, gripper group, named pose 등
    robot_description_semantic = {
        'robot_description_semantic': load_file(
            'arm6_moveit_config_pkg1',
            'config/axis6_gripper1.srdf'
        )
    }

    # IK solver 설정
    robot_description_kinematics = {
        'robot_description_kinematics': load_yaml(
            'arm6_moveit_config_pkg1',
            'config/kinematics.yaml'
        )
    }

    # joint limit 설정
    robot_description_planning = {
        'robot_description_planning': load_yaml(
            'arm6_moveit_config_pkg1',
            'config/joint_limits.yaml'
        )
    }

    # Servo 설정
    servo_yaml = load_yaml(
        'arm6_moveit_config_pkg1',
        'config/servo_axis6.yaml'
    )

    servo_params = {
        'moveit_servo': servo_yaml
    }

    servo_node = Node(
        package='moveit_servo',
        executable='servo_node_main',
        name='servo_node',
        output='screen',
        parameters=[
            servo_params,
            robot_description,
            robot_description_semantic,
            robot_description_kinematics,
            robot_description_planning,
            {'use_sim_time': True}
        ]
    )

    return LaunchDescription([
        servo_node
    ])