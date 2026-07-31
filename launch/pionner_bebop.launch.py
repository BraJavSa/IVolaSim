import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from webots_ros2_driver.webots_launcher import WebotsLauncher

def generate_launch_description():
    package_dir = get_package_share_directory('neroFly')
    
    world_path = os.path.join(package_dir, 'worlds', 'bebop_pionner.wbt')

    webots = WebotsLauncher(world=world_path, mode='realtime')

    # Simulation nodes
    simulator_node = Node(
        package='neroFly',
        executable='simulator_node',
        name='neroFlyulator',
        additional_env={'WEBOTS_CONTROLLER_URL': 'bebop'},
        output='screen'
    )

    pionner_node = Node(
        package='neroFly',
        executable='pionner_node',
        name='pioneer_controller',
        additional_env={'WEBOTS_CONTROLLER_URL': 'pioneer_3at'},
        output='screen'
    )

    # Core nodes from neroControl
    safety_watchdog = Node(
        package='neroControl',
        executable='safety_watchdog',
        name='safety_watchdog',
        output='screen'
    )

    tf_odom_to_map = Node(
        package='neroControl',
        executable='tf_odom_to_map',
        name='tf_odom_to_map',
        output='screen'
    )
    
    initial_frame = Node(
        package='neroControl',
        executable='initial_frame.py',
        name='initial_frame',
        output='screen'
    )

    isfly = Node(
        package='neroControl',
        executable='isfly',
        name='isfly',
        output='screen',
    )

    bebop_control_gui = Node(
        package='neroControl',
        executable='bebop_control_gui.py',
        name='bebop_control_gui',
        output='screen'
    )

    # Gimbal and camera transform broadcaster
    tf_camera = Node(
        package='neroControl',
        executable='tf_camera',
        name='camera_tf_with_gimbal',
        output='screen'
    )

    return LaunchDescription([
        webots,
        simulator_node,
        pionner_node,
        safety_watchdog,
        tf_odom_to_map,
        initial_frame,
        isfly,
        bebop_control_gui,
        tf_camera
    ])