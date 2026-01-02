---
title: Chapter 3 - Navigation with Nav2
description: Understanding localization, mapping, and path planning for humanoid robots
sidebar_position: 4
---

# Chapter 3: Navigation with Nav2

## Learning Objectives
- Understand the Nav2 framework for robot navigation
- Implement localization and mapping for humanoid robots
- Design path planning algorithms for bipedal navigation
- Address bipedal navigation challenges in humanoid robots
- Integrate navigation systems with perception and control
- Evaluate navigation system performance

## Introduction
Navigation is a fundamental capability for mobile robots, enabling them to move autonomously from one location to another. For humanoid robots, navigation presents unique challenges due to their bipedal locomotion, balance requirements, and complex dynamics. The Navigation 2 (Nav2) framework provides a comprehensive solution for robot navigation, building on the success of the original Navigation stack in ROS 1.

Nav2 is designed to be modular, flexible, and robust, supporting various robot types and navigation scenarios. For humanoid robots, Nav2 must be adapted to account for the specific challenges of bipedal locomotion, including balance constraints, limited turning radius, and the need for stable foot placement.

## Nav2 Architecture

### Core Components
Nav2 consists of several key components that work together:

1. **Navigation System**: The main orchestrator that manages navigation tasks
2. **Planner Server**: Generates global and local paths
3. **Controller Server**: Executes path following
4. **Recovery Server**: Handles navigation failures
5. **BT Navigator**: Behavior tree-based navigation execution

### Navigation System States
The Nav2 system operates in different states:
- **IDLE**: No navigation task is active
- **NAVIGATING**: Following a path to a goal
- **RECOVERING**: Attempting to recover from a navigation failure
- **SPINNING**: Rotating in place to clear space
- **BACKING_UP**: Moving backward to clear space
- **WAITING_FOR_GOAL**: Waiting for a new navigation goal

### Behavior Trees
Nav2 uses behavior trees for navigation execution:
```
NavigateToPose
├── ComputePathToPose
├── FollowPath
│   ├── SmoothPath
│   └── FollowPath
│       ├── IsPathValid
│       ├── IsGoalReached
│       ├── IsGoalValid
│       └── ComputeVelocity
└── Spin/Backup/Wait (recovery behaviors)
```

## Localization for Humanoid Robots

### Localization Challenges
Humanoid robots face specific localization challenges:
- **Sensor placement**: IMUs and cameras at different heights than wheeled robots
- **Dynamic motion**: Balance adjustments affecting sensor readings
- **Footstep planning**: Need for precise localization for safe stepping
- **Limited field of view**: Sensors may not see landmarks during navigation

### AMCL (Adaptive Monte Carlo Localization)
AMCL is commonly used for 2D localization:
```yaml
amcl:
  ros__parameters:
    use_sim_time: False
    alpha1: 0.2
    alpha2: 0.2
    alpha3: 0.2
    alpha4: 0.2
    alpha5: 0.2
    base_frame_id: "base_footprint"  # Important for humanoid
    beam_skip_distance: 0.5
    beam_skip_error_threshold: 0.9
    beam_skip_threshold: 0.3
    do_beamskip: false
    global_frame_id: "map"
    lambda_short: 0.1
    laser_likelihood_max_dist: 2.0
    laser_max_range: 100.0
    laser_min_range: -1.0
    laser_model_type: "likelihood_field"
    max_beams: 60
    max_particles: 2000
    min_particles: 500
    odom_frame_id: "odom"
    pf_err: 0.05
    pf_z: 0.99
    recovery_alpha_fast: 0.0
    recovery_alpha_slow: 0.0
    resample_interval: 1
    robot_model_type: "nav2_amcl::DifferentialMotionModel"
    save_pose_rate: 0.5
    sigma_hit: 0.2
    tf_broadcast: true
    transform_tolerance: 1.0
    update_min_a: 0.2
    update_min_d: 0.2
    z_hit: 0.5
    z_max: 0.05
    z_rand: 0.5
    z_short: 0.05
```

### Localization for Bipedal Robots
For humanoid robots, localization parameters need adjustment:
- **Base frame**: Use `base_footprint` or `base_link` appropriately
- **Odom frame**: Ensure proper relationship with footstep planning
- **Sensor fusion**: Integrate IMU data for better pose estimation
- **Dynamic model**: Account for bipedal motion characteristics

## Mapping for Humanoid Navigation

### Occupancy Grid Mapping
Occupancy grid maps represent the environment as a 2D grid of occupied, free, and unknown spaces:
- **Resolution**: Typically 5-10cm for humanoid navigation
- **Update frequency**: Balance between accuracy and computational load
- **Sensor fusion**: Combine data from multiple sensors (LiDAR, cameras, sonar)

### SLAM for Humanoid Robots
Simultaneous Localization and Mapping (SLAM) is crucial for unknown environments:
- **Cartographer**: Google's SLAM solution, good for humanoid robots
- **ORB-SLAM**: Visual SLAM using camera data
- **LOAM**: LiDAR-based mapping and localization

Example Cartographer configuration for humanoid:
```lua
-- cartographer.lua
options = {
  tracking_frame = "base_footprint",
  published_frame = "odom",
  map_frame = "map",
  odom_frame = "odom",
  provide_odom_frame = false,
  use_odometry = true,
  use_horizontal_laser = true,
  use_horizontal_multi_echo_laser = false,
  num_lasers_3d = 0,
  lookup_transform_timeout_sec = 0.2,
  submap_publish_period_sec = 0.3,
  pose_publish_period_sec = 5e-03,
  trajectory_publish_period_sec = 30e-03,
}

MAP_BUILDER.use_trajectory_builder_2d = true

TRAJECTORY_BUILDER_2D.min_range = 0.1
TRAJECTORY_BUILDER_2D.max_range = 10.
TRAJECTORY_BUILDER_2D.missing_data_ray_length = 5.
TRAJECTORY_BUILDER_2D.use_imu_data = true
TRAJECTORY_BUILDER_2D.use_odometry = true
TRAJECTORY_BUILDER_2D.odometry_sampling_ratio = 1
TRAJECTORY_BUILDER_2D.imu_sampling_ratio = 1

POSE_GRAPH.optimize_every_n_nodes = 100

return options
```

## Path Planning Fundamentals

### Global Path Planning
Global planners compute a path from start to goal:
- **A* Algorithm**: Optimal path finding with heuristic
- **Dijkstra**: Optimal path finding without heuristic
- **Theta* Algorithm**: Any-angle path planning
- **Potential Fields**: Gradient-based path planning

### Local Path Planning
Local planners execute the global path while avoiding obstacles:
- **DWA (Dynamic Window Approach)**: Velocity-based obstacle avoidance
- **Teb Local Planner**: Timed Elastic Band for smooth trajectories
- **MPC (Model Predictive Control)**: Optimization-based control

### Path Planning for Humanoids
Humanoid-specific path planning considerations:
- **Footstep planning**: Generate stable footstep sequences
- **Balance constraints**: Maintain center of mass within support polygon
- **Step size limits**: Respect maximum step length and height
- **Turning radius**: Account for limited turning capability

## Bipedal Navigation Challenges

### Balance and Stability
Bipedal navigation requires constant balance maintenance:
- **ZMP (Zero Moment Point)**: Maintain stability during walking
- **Capture Point**: Predict where to place feet for stability
- **COM (Center of Mass) control**: Maintain balance during motion
- **Step timing**: Coordinate steps with balance control

### Footstep Planning
Critical for humanoid navigation:
- **Stable foot placement**: Ensure each step is stable
- **Obstacle avoidance**: Navigate around obstacles with feet
- **Step size optimization**: Balance efficiency with stability
- **Terrain adaptation**: Adjust for uneven surfaces

### Dynamic Constraints
Humanoid robots have unique dynamic constraints:
- **Limited acceleration**: Cannot accelerate/decelerate rapidly
- **Turning limitations**: Difficult to turn in place
- **Step height**: Limited ability to step over obstacles
- **Ground clearance**: Need to lift feet during walking

## Nav2 Configuration for Humanoid Robots

### Costmap Configuration
Costmaps define navigation constraints:
```yaml
global_costmap:
  global_costmap:
    ros__parameters:
      update_frequency: 5.0
      publish_frequency: 2.0
      width: 20
      height: 20
      resolution: 0.05  # Higher resolution for humanoid precision
      origin_x: -10.0
      origin_y: -10.0
      robot_base_frame: base_footprint
      transform_tolerance: 0.2
      footprint: [[-0.3, -0.3], [-0.3, 0.3], [0.3, 0.3], [0.3, -0.3]]
      plugins: ["static_layer", "obstacle_layer", "inflation_layer"]
      inflation_layer:
        inflation_radius: 0.5  # Larger for humanoid safety
        cost_scaling_factor: 3.0
      static_layer:
        map_subscribe_transient_local: true
      obstacle_layer:
        enabled: true
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0  # Humanoid height consideration
          clearing: true
          marking: true
          data_type: "LaserScan"

local_costmap:
  local_costmap:
    ros__parameters:
      update_frequency: 10.0
      publish_frequency: 5.0
      width: 5
      height: 5
      resolution: 0.05
      robot_base_frame: base_footprint
      transform_tolerance: 0.2
      footprint: [[-0.3, -0.3], [-0.3, 0.3], [0.3, 0.3], [0.3, -0.3]]
      plugins: ["obstacle_layer", "voxel_layer", "inflation_layer"]
      inflation_layer:
        inflation_radius: 0.4
        cost_scaling_factor: 3.0
      obstacle_layer:
        enabled: true
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: true
          marking: true
          data_type: "LaserScan"
      voxel_layer:
        enabled: true
        publish_voxel_map: true
        origin_z: 0.0
        z_resolution: 0.2
        z_voxels: 10
        max_obstacle_height: 2.0
        mark_threshold: 0
        observation_sources: scan
        scan:
          topic: /scan
          max_obstacle_height: 2.0
          clearing: true
          marking: true
          data_type: "LaserScan"
```

### Controller Configuration
Controller parameters for humanoid robots:
```yaml
controller_server:
  ros__parameters:
    controller_frequency: 20.0  # Lower for humanoid stability
    min_x_velocity_threshold: 0.05
    min_y_velocity_threshold: 0.05
    min_theta_velocity_threshold: 0.05
    progress_checker_plugin: "progress_checker"
    goal_checker_plugin: "goal_checker"
    controller_plugins: ["FollowPath"]

    # Progress checker parameters
    progress_checker:
      plugin: "nav2_controller::SimpleProgressChecker"
      required_movement_radius: 0.5  # Larger for humanoid
      movement_time_allowance: 10.0

    # Goal checker parameters
    goal_checker:
      plugin: "nav2_controller::SimpleGoalChecker"
      xy_goal_tolerance: 0.25  # Larger tolerance for humanoid
      yaw_goal_tolerance: 0.25
      stateful: true

    # Follow path controller
    FollowPath:
      plugin: "nav2_rotation_shim_controller::RotationShimController"
      primary_controller: "nav2_regulated_pure_pursuit_controller::RegulatedPurePursuitController"
      rotation_wait_timeout: 5.0

      # Pure pursuit controller
      nav2_regulated_pure_pursuit_controller::RegulatedPurePursuitController:
        plugin: "nav2_regulated_pure_pursuit_controller::RegulatedPurePursuitController"
        desired_linear_vel: 0.3  # Slower for humanoid stability
        max_linear_accel: 0.2    # Lower acceleration for humanoid
        max_linear_decel: 0.2
        lookahead_dist: 0.6
        min_lookahead_dist: 0.3
        max_lookahead_dist: 0.9
        lookahead_time: 1.5
        rotate_to_heading_angular_vel: 1.0
        max_angular_accel: 0.5
        goal_dist_tol: 0.25
```

## Integration with Perception Systems

### Sensor Integration
Nav2 integrates with various sensors:
- **LiDAR**: Primary obstacle detection
- **Cameras**: Visual obstacle detection and mapping
- **IMU**: Balance and orientation information
- **Force/Torque sensors**: Ground contact detection

### Perception-Action Loop
The navigation perception-action loop:
1. **Perception**: Sense environment using various sensors
2. **Processing**: Update costmaps with sensor data
3. **Planning**: Compute safe path to goal
4. **Execution**: Control robot to follow path
5. **Monitoring**: Check for obstacles and replan if needed

Example sensor integration node:
```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan, Imu
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import numpy as np

class HumanoidNavigationSensorNode(Node):
    def __init__(self):
        super().__init__('humanoid_nav_sensor_node')
        
        # Subscriptions
        self.scan_sub = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10)
        self.imu_sub = self.create_subscription(
            Imu, '/imu', self.imu_callback, 10)
        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10)
        
        # Publishers
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Internal state
        self.imu_data = None
        self.odom_data = None
        self.safety_margin = 0.5  # meters
        
    def scan_callback(self, msg):
        # Process laser scan for obstacle detection
        min_distance = min([r for r in msg.ranges if not np.isnan(r) and r > 0])
        
        if min_distance < self.safety_margin:
            # Emergency stop or slow down
            self.emergency_stop()
        else:
            # Continue normal navigation
            self.continue_navigation()
    
    def imu_callback(self, msg):
        # Process IMU data for balance information
        self.imu_data = {
            'orientation': [msg.orientation.x, msg.orientation.y, 
                           msg.orientation.z, msg.orientation.w],
            'angular_velocity': [msg.angular_velocity.x, msg.angular_velocity.y, 
                                msg.angular_velocity.z],
            'linear_acceleration': [msg.linear_acceleration.x, 
                                   msg.linear_acceleration.y, 
                                   msg.linear_acceleration.z]
        }
        
        # Check for balance issues
        self.check_balance()
    
    def odom_callback(self, msg):
        # Process odometry for navigation
        self.odom_data = msg
    
    def emergency_stop(self):
        cmd = Twist()
        cmd.linear.x = 0.0
        cmd.angular.z = 0.0
        self.cmd_pub.publish(cmd)
        
        self.get_logger().warn('Emergency stop triggered!')
    
    def continue_navigation(self):
        # Continue with normal navigation commands
        pass
    
    def check_balance(self):
        if self.imu_data:
            # Check if robot is tilting too much
            orientation = self.imu_data['orientation']
            # Convert quaternion to roll/pitch for balance check
            # If tilt exceeds threshold, adjust navigation behavior
            pass
```

## Evaluation and Performance Metrics

### Navigation Performance Metrics
Key metrics for evaluating navigation systems:
- **Success Rate**: Percentage of successful navigation attempts
- **Time to Goal**: Time taken to reach the goal
- **Path Efficiency**: Ratio of actual path length to optimal path
- **Safety**: Number of collisions or near-misses
- **Smoothness**: How smoothly the robot navigates

### Testing Methodologies
- **Simulation Testing**: Test in various simulated environments
- **Real-World Testing**: Validate in actual environments
- **Edge Case Testing**: Test with unusual scenarios
- **Stress Testing**: Test with challenging conditions

### Benchmarking
Standard benchmarks for navigation:
- **Navigation 2020**: Standardized navigation benchmark
- **TurtleBot3 Navigation Challenge**: Practical navigation tasks
- **Custom humanoid scenarios**: Bipedal-specific challenges

## Advanced Navigation Techniques

### Multi-Floor Navigation
For humanoid robots operating in multi-story buildings:
- **Elevator navigation**: Autonomous elevator use
- **Stair climbing**: Specialized stair navigation algorithms
- **Map management**: Handling multiple floor maps

### Social Navigation
Humanoid robots need to navigate around humans:
- **Social force models**: Simulate human-like navigation behavior
- **Personal space**: Respect human comfort zones
- **Predictive navigation**: Anticipate human movements

### Formation Navigation
Multiple humanoid robots navigating together:
- **Leader-follower formations**: Coordinated movement
- **Communication protocols**: Share navigation information
- **Collision avoidance**: Between robots in formation

## Troubleshooting Common Issues

### Localization Problems
- **Poor initial pose**: Use better initialization methods
- **Drift over time**: Implement loop closure or relocalization
- **Sensor noise**: Apply appropriate filtering

### Path Planning Issues
- **Getting stuck**: Implement better recovery behaviors
- **Inefficient paths**: Tune planner parameters
- **Collision**: Adjust costmap inflation parameters

### Navigation Failures
- **Frequent replanning**: Adjust local planner parameters
- **Oscillation**: Tune controller parameters
- **Timeouts**: Increase time allowances

## Summary
This chapter covered navigation with Nav2 specifically for humanoid robots, addressing localization, mapping, path planning, and bipedal navigation challenges. We explored Nav2 architecture, configuration for humanoid robots, and integration with perception systems. Navigation for humanoid robots requires special consideration of balance, footstep planning, and dynamic constraints. In the next module, we'll explore Vision-Language-Action systems that integrate these navigation capabilities with higher-level AI.

## Key Terms
- **Nav2**: Navigation 2 framework for ROS 2
- **SLAM**: Simultaneous Localization and Mapping
- **AMCL**: Adaptive Monte Carlo Localization
- **ZMP**: Zero Moment Point for balance control
- **Footstep Planning**: Planning stable foot placements
- **Costmap**: Grid representation of navigation constraints
- **Behavior Tree**: Hierarchical task execution structure
- **Bipedal Navigation**: Two-legged robot navigation