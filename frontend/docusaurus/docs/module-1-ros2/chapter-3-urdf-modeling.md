---
title: Chapter 3 - Humanoid Modeling with URDF
description: Understanding URDF for humanoid kinematics and sensors
sidebar_position: 4
---

# Chapter 3: Humanoid Modeling with URDF

## Learning Objectives
- Understand the structure of URDF (Unified Robot Description Format)
- Create URDF models for humanoid robots with links, joints, and frames
- Model sensors and actuators in URDF
- Prepare URDF models for simulation in Gazebo, Isaac, and Unity
- Apply simulation-first safety principles in robot modeling

## Introduction
Unified Robot Description Format (URDF) is the standard for representing robot models in ROS. For humanoid robots, URDF provides a comprehensive way to describe the robot's physical structure, including links (rigid bodies), joints (connections between links), sensors, and actuators. A well-designed URDF model is essential for simulation, visualization, control, and planning.

Humanoid robots present unique challenges in modeling due to their complex kinematics, multiple degrees of freedom, and the need for balance and coordination. This chapter will explore how to create accurate URDF models that capture the essential characteristics of humanoid robots while being suitable for simulation and control.

## URDF Structure Overview
A URDF file is an XML document that describes a robot's structure. The basic elements include:

- **Links**: Rigid bodies with physical properties
- **Joints**: Connections between links with kinematic properties
- **Materials**: Visual appearance properties
- **Gazebo plugins**: Simulation-specific extensions

The structure typically follows this pattern:
```xml
<robot name="humanoid_robot">
  <!-- Links -->
  <link name="base_link">
    <!-- Link properties -->
  </link>
  
  <!-- Joints -->
  <joint name="joint_name" type="joint_type">
    <parent link="parent_link"/>
    <child link="child_link"/>
    <!-- Joint properties -->
  </joint>
  
  <!-- Materials -->
  <material name="color_name">
    <color rgba="r g b a"/>
  </material>
</robot>
```

## Links: The Building Blocks
Links represent rigid bodies in the robot. Each link contains:

### Visual Properties
- Geometry (shape and dimensions)
- Material (color and appearance)
- Origin (position and orientation relative to joint)

### Collision Properties
- Collision geometry (for physics simulation)
- Often simplified compared to visual geometry for performance

### Inertial Properties
- Mass
- Center of mass
- Inertia matrix (moment of inertia)

Example link definition:
```xml
<link name="torso">
  <visual>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <geometry>
      <mesh filename="package://humanoid_description/meshes/torso.dae"/>
    </geometry>
    <material name="light_grey">
      <color rgba="0.7 0.7 0.7 1.0"/>
    </material>
  </visual>
  
  <collision>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <geometry>
      <box size="0.2 0.15 0.4"/>
    </geometry>
  </collision>
  
  <inertial>
    <mass value="5.0"/>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.2" iyz="0.0" izz="0.15"/>
  </inertial>
</link>
```

## Joints: Connecting the Links
Joints define how links move relative to each other. Common joint types for humanoid robots:

### Revolute Joints
- Single axis of rotation
- Limited by position, velocity, and effort constraints
- Used for most humanoid joints (elbows, knees, etc.)

```xml
<joint name="left_knee_joint" type="revolute">
  <parent link="left_thigh"/>
  <child link="left_shin"/>
  <origin xyz="0 0 -0.4" rpy="0 0 0"/>
  <axis xyz="1 0 0"/>
  <limit lower="-2.0" upper="0.5" effort="100" velocity="3.0"/>
  <dynamics damping="1.0" friction="0.1"/>
</joint>
```

### Continuous Joints
- Unlimited rotation around single axis
- Used for wheels or joints without position limits

### Fixed Joints
- No movement between links
- Used to attach sensors or combine parts

### Floating Joints
- Six degrees of freedom
- Used for base of floating robots

## Humanoid Kinematics
Humanoid robots have complex kinematic structures that require careful modeling:

### Kinematic Chains
- Leg chains (hip → knee → ankle → foot)
- Arm chains (shoulder → elbow → wrist → hand)
- Spine and head chain (torso → neck → head)

### Degrees of Freedom
Humanoid robots typically have 20-40+ degrees of freedom:
- 6 DOF per leg (hip: 3, knee: 1, ankle: 2)
- 7 DOF per arm (shoulder: 3, elbow: 1, wrist: 3)
- 3-6 DOF for spine and head

### Kinematic Constraints
- Joint limits to prevent self-collision
- Coupled joints for coordinated movement
- Passive joints for underactuated systems

## Sensors and Actuators Modeling
URDF can describe sensors and actuators attached to the robot:

### Sensor Mounting
```xml
<link name="camera_link">
  <visual>
    <geometry>
      <box size="0.02 0.05 0.02"/>
    </geometry>
  </visual>
  <collision>
    <geometry>
      <box size="0.02 0.05 0.02"/>
    </geometry>
  </collision>
</link>

<joint name="camera_joint" type="fixed">
  <parent link="head"/>
  <child link="camera_link"/>
  <origin xyz="0.05 0 0.1" rpy="0 0 0"/>
</joint>
```

### IMU Mounting
```xml
<gazebo reference="torso">
  <sensor name="imu_sensor" type="imu">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <imu>
      <noise>
        <type>gaussian</type>
        <rate>
          <mean>0.0</mean>
          <stddev>2e-4</stddev>
        </rate>
        <accel>
          <mean>0.0</mean>
          <stddev>1.7e-2</stddev>
        </accel>
      </noise>
    </imu>
  </sensor>
</gazebo>
```

## Preparing URDF for Simulation
Different simulation environments require specific considerations:

### Gazebo Simulation
- Add Gazebo-specific plugins for physics and sensors
- Define materials for visual appearance
- Set appropriate friction and damping parameters

Example Gazebo plugin for differential drive:
```xml
<gazebo>
  <plugin name="diff_drive" filename="libgazebo_ros_diff_drive.so">
    <left_joint>left_wheel_joint</left_joint>
    <right_joint>right_wheel_joint</right_joint>
    <wheel_separation>0.3</wheel_separation>
    <wheel_diameter>0.15</wheel_diameter>
  </plugin>
</gazebo>
```

### Isaac Simulation
- Use USD-compatible formats when possible
- Ensure proper mass and inertia properties
- Define collision properties for physics simulation

### Unity Simulation
- Export to appropriate formats (FBX, OBJ)
- Ensure proper scaling and coordinate system alignment
- Include joint information for animation

## Simulation-First Safety Principles
When modeling robots for simulation, safety considerations are paramount:

### Physical Constraints
- Implement joint limits to prevent damage
- Model actuator effort limits
- Include collision avoidance in design

### Simulation Safety
- Validate URDF for self-collisions
- Test extreme poses for potential damage
- Include safety margins in joint limits

### Model Validation
- Verify mass properties are realistic
- Check that inertial tensors are physically valid
- Test kinematic solutions for reachability

## URDF Best Practices for Humanoids
### 1. Proper Mass Distribution
```xml
<!-- Good: Realistic mass distribution -->
<inertial>
  <mass value="2.5"/>
  <origin xyz="0 0 0"/>
  <inertia ixx="0.05" ixy="0" ixz="0" iyy="0.06" iyz="0" izz="0.02"/>
</inertial>

<!-- Avoid: Unphysical inertia values -->
<inertial>
  <mass value="2.5"/>
  <origin xyz="0 0 0"/>
  <inertia ixx="0" ixy="0" ixz="0" iyy="0" iyz="0" izz="0"/>  <!-- Zero inertia! -->
</inertial>
```

### 2. Hierarchical Structure
Organize the URDF with a clear hierarchy:
```
base_link
├── torso
│   ├── head
│   ├── left_arm
│   │   ├── left_forearm
│   │   └── left_hand
│   ├── right_arm
│   │   ├── right_forearm
│   │   └── right_hand
│   ├── left_leg
│   │   ├── left_shin
│   │   └── left_foot
│   └── right_leg
│       ├── right_shin
│       └── right_foot
```

### 3. Consistent Naming
Use consistent naming conventions:
- Joints: `{side}_{joint_name}_joint` (e.g., `left_knee_joint`)
- Links: `{side}_{link_name}` (e.g., `right_upper_arm`)
- Avoid spaces and special characters

## URDF Tools and Validation
Several tools help with URDF creation and validation:

### check_urdf
Command-line tool to validate URDF syntax and structure:
```bash
check_urdf /path/to/robot.urdf
```

### rviz
Visualize the robot model and check kinematics:
```bash
ros2 run rviz2 rviz2
```

### gazebo
Test physics simulation and dynamics:
```bash
gazebo --verbose /path/to/robot.world
```

## Example: Simple Humanoid URDF
Here's a simplified example of a humanoid leg:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid_leg">
  <!-- Base link -->
  <link name="base_link">
    <inertial>
      <mass value="0.1"/>
      <origin xyz="0 0 0"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
  </link>

  <!-- Hip joint and link -->
  <joint name="hip_joint" type="revolute">
    <parent link="base_link"/>
    <child link="thigh"/>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="3"/>
  </joint>

  <link name="thigh">
    <visual>
      <geometry>
        <cylinder length="0.4" radius="0.05"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.4" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="2.0"/>
      <origin xyz="0 0 -0.2"/>
      <inertia ixx="0.04" ixy="0" ixz="0" iyy="0.04" iyz="0" izz="0.008"/>
    </inertial>
  </link>

  <!-- Knee joint and link -->
  <joint name="knee_joint" type="revolute">
    <parent link="thigh"/>
    <child link="shin"/>
    <origin xyz="0 0 -0.4" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="0" upper="2.5" effort="100" velocity="3"/>
  </joint>

  <link name="shin">
    <visual>
      <geometry>
        <cylinder length="0.4" radius="0.04"/>
      </geometry>
      <material name="red">
        <color rgba="1 0 0 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.4" radius="0.04"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.5"/>
      <origin xyz="0 0 -0.2"/>
      <inertia ixx="0.03" ixy="0" ixz="0" iyy="0.03" iyz="0" izz="0.006"/>
    </inertial>
  </link>
</robot>
```

## Summary
This chapter covered the fundamentals of URDF for humanoid robot modeling, including links, joints, sensors, and simulation preparation. We discussed best practices for creating accurate and safe models, with special attention to humanoid-specific requirements. URDF is a critical component for simulation, control, and planning of humanoid robots. In the next module, we'll explore digital twins and simulation environments.

## Key Terms
- **URDF**: Unified Robot Description Format for robot modeling
- **Link**: Rigid body in a robot model
- **Joint**: Connection between links with kinematic properties
- **Inertial Properties**: Mass, center of mass, and moment of inertia
- **Kinematic Chain**: Series of links connected by joints
- **Degrees of Freedom (DOF)**: Independent parameters defining robot configuration
- **Simulation-First Design**: Designing robots with simulation in mind for safety
- **Gazebo Plugins**: Extensions for physics and sensor simulation