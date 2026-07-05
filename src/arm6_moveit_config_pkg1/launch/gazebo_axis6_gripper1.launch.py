import os

from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    robot_description_content = Command([
        'xacro ',
        PathJoinSubstitution([
            FindPackageShare('arm6_moveit_config_pkg1'),
            'config',
            'axis6_gripper1_gz1.urdf.xacro'
        ])
    ])

    robot_description = {
        'robot_description': robot_description_content,
        'use_sim_time': True
    }

    # 1. robot_state_publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    # 2. Gazebo Fortress 실행
    gazebo_node = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', 'empty.sdf'],
        output='screen'
    )

    # 3. Gazebo에 robot_description으로부터 로봇 spawn
    spawn_robot_node = Node(
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'axis6_gripper1',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.0'
        ]
    )

    # 4. controller spawner들
    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen'
    )

    arm_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['arm_controller'],
        output='screen'
    )

    gripper_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['gripper_controller'],
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher_node,
        gazebo_node,

        # Gazebo가 먼저 켜진 뒤 로봇 spawn
        TimerAction(
            period=3.0,
            actions=[spawn_robot_node]
        ),

        # 로봇 spawn 후 gz_ros2_control controller_manager가 뜬 뒤 controller 활성화
        TimerAction(
            period=6.0,
            actions=[
                joint_state_broadcaster_spawner,
                arm_controller_spawner,
                gripper_controller_spawner
            ]
        ),
    ])