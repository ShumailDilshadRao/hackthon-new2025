---
title: Chapter 2 - Python AI Agents with ROS 2 (rclpy)
description: Connecting Python AI agents to ROS 2 controllers using rclpy
sidebar_position: 3
---

# Chapter 2: Python AI Agents with ROS 2 (rclpy)

## Learning Objectives
- Understand the rclpy client library for ROS 2
- Implement Python AI agents that interact with ROS 2 systems
- Design AI perception → action pipelines
- Understand Quality of Service (QoS) parameters and their impact on humanoid control stability
- Create message-based control loops for humanoid robots

## Introduction
Python is one of the most popular languages for AI and machine learning development, making it essential to connect Python-based AI agents to ROS 2 robotic systems. The `rclpy` library provides the Python client API for ROS 2, enabling seamless integration between AI algorithms and robotic control systems.

This chapter will explore how to bridge the gap between high-level AI agents and low-level robot controllers using ROS 2's communication infrastructure. We'll focus on creating perception-action loops that are critical for autonomous humanoid behavior.

## Understanding rclpy
`rclpy` is the Python client library for ROS 2, providing:

- Node creation and management
- Publisher and subscriber interfaces
- Service client and server implementations
- Action client and server interfaces
- Parameter management
- Time and duration utilities

The library abstracts the underlying DDS communication layer, allowing Python developers to focus on application logic while maintaining the benefits of ROS 2's distributed architecture.

## Creating ROS 2 Nodes in Python
A basic ROS 2 node in Python follows this structure:

```python
import rclpy
from rclpy.node import Node

class AIAgentNode(Node):
    def __init__(self):
        super().__init__('ai_agent_node')
        # Initialize publishers, subscribers, etc.
        self.get_logger().info('AI Agent Node initialized')

def main(args=None):
    rclpy.init(args=args)
    ai_agent_node = AIAgentNode()
    
    try:
        rclpy.spin(ai_agent_node)
    except KeyboardInterrupt:
        pass
    finally:
        ai_agent_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Publishers and Subscribers
The publish-subscribe model is fundamental to ROS 2 communication. For AI agents, this pattern is used to:

- Subscribe to sensor data (camera images, LiDAR scans, IMU readings)
- Publish control commands (joint positions, velocities, torques)
- Share intermediate processing results

Example of subscribing to sensor data:
```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, Imu
import cv2
from cv_bridge import CvBridge

class PerceptionNode(Node):
    def __init__(self):
        super().__init__('perception_node')
        self.subscription = self.create_subscription(
            Image,
            'camera/image_raw',
            self.image_callback,
            10)  # QoS profile with queue size of 10
        self.cv_bridge = CvBridge()
        
    def image_callback(self, msg):
        # Convert ROS image message to OpenCV format
        cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        
        # Process image with AI algorithm
        result = self.ai_processing(cv_image)
        
        # Publish results
        self.publish_result(result)
    
    def ai_processing(self, image):
        # Your AI algorithm here
        # e.g., object detection, classification, etc.
        pass
```

## Services and Actions
For more complex interactions, ROS 2 provides services and actions:

- **Services**: Request-response communication for synchronous operations
- **Actions**: Long-running tasks with feedback, goal preemption, and result reporting

Services are useful for:
- Requesting specific robot behaviors
- Saving maps or calibration data
- Changing robot state

Actions are ideal for:
- Navigation tasks
- Manipulation sequences
- Complex multi-step behaviors

## AI Perception → Action Pipelines
Creating effective perception-action pipelines involves several key components:

### 1. Data Acquisition
- Subscribe to relevant sensor topics
- Synchronize data from multiple sensors
- Handle different data rates and timestamps

### 2. AI Processing
- Apply machine learning models to sensor data
- Perform computer vision, NLP, or other AI tasks
- Generate actionable insights from perception

### 3. Decision Making
- Interpret AI results in the context of robot goals
- Plan appropriate actions based on perception
- Consider safety and feasibility constraints

### 4. Action Execution
- Publish commands to robot controllers
- Monitor execution and adjust as needed
- Provide feedback for learning and adaptation

Example pipeline:
```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, JointState
from geometry_msgs.msg import Twist
from std_msgs.msg import String
import numpy as np

class PerceptionActionPipeline(Node):
    def __init__(self):
        super().__init__('perception_action_pipeline')
        
        # Subscriptions
        self.image_sub = self.create_subscription(
            Image, 'camera/image_raw', self.image_callback, 10)
        self.joint_sub = self.create_subscription(
            JointState, 'joint_states', self.joint_callback, 10)
        
        # Publishers
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.status_pub = self.create_publisher(String, 'ai_status', 10)
        
        # Internal state
        self.current_image = None
        self.current_joints = None
        
    def image_callback(self, msg):
        self.current_image = msg
        self.process_perception_action()
        
    def joint_callback(self, msg):
        self.current_joints = msg
        
    def process_perception_action(self):
        if self.current_image is not None and self.current_joints is not None:
            # Process perception
            ai_result = self.run_ai_model(self.current_image)
            
            # Generate action based on perception
            action = self.generate_action(ai_result, self.current_joints)
            
            # Execute action
            self.cmd_pub.publish(action)
            
            # Publish status
            status_msg = String()
            status_msg.data = f"Action executed: {action}"
            self.status_pub.publish(status_msg)
    
    def run_ai_model(self, image_msg):
        # Convert image and run AI model
        # Return processed result
        pass
        
    def generate_action(self, ai_result, joint_state):
        # Generate appropriate action based on AI result
        # Return Twist message or other command
        pass
```

## Quality of Service (QoS) Parameters
QoS parameters are crucial for humanoid control stability, especially when dealing with real-time constraints:

### Reliability
- **Reliable**: All messages are guaranteed to be delivered
- **Best Effort**: Messages may be lost, but lower latency

For safety-critical control commands, use reliable delivery. For sensor data where some loss is acceptable, best effort may be sufficient.

### Durability
- **Volatile**: Only new messages after subscription
- **Transient Local**: All messages including historical ones

For configuration parameters, use transient local to ensure new nodes get the latest configuration.

### History
- **Keep Last**: Maintain only the most recent N messages
- **Keep All**: Maintain all messages (use with caution)

### Depth
The queue size for messages. Larger queues can handle burst traffic but increase latency.

Example with custom QoS:
```python
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

# For safety-critical control
control_qos = QoSProfile(
    depth=1,
    reliability=ReliabilityPolicy.RELIABLE,
    history=HistoryPolicy.KEEP_LAST
)

# For sensor data where some loss is acceptable
sensor_qos = QoSProfile(
    depth=10,
    reliability=ReliabilityPolicy.BEST_EFFORT,
    history=HistoryPolicy.KEEP_LAST
)

self.control_pub = self.create_publisher(Twist, 'cmd_vel', control_qos)
self.sensor_sub = self.create_subscription(Image, 'camera/image_raw', callback, sensor_qos)
```

## Message-Based Control Loops
Creating stable control loops in ROS 2 requires careful consideration of timing, message rates, and feedback mechanisms:

### Rate-Controlled Loops
```python
def control_loop(self):
    timer_period = 0.1  # seconds
    self.timer = self.create_timer(timer_period, self.control_step)
    
def control_step(self):
    # Get current state
    current_state = self.get_current_state()
    
    # Compute control action
    control_cmd = self.compute_control(current_state)
    
    # Publish command
    self.cmd_pub.publish(control_cmd)
```

### Feedback Integration
```python
class FeedbackController(Node):
    def __init__(self):
        super().__init__('feedback_controller')
        
        # Command publisher
        self.cmd_pub = self.create_publisher(JointCommand, 'joint_commands', 10)
        
        # Feedback subscriber
        self.feedback_sub = self.create_subscription(
            JointState, 'joint_states', self.feedback_callback, 10)
        
        # Control timer
        self.timer = self.create_timer(0.05, self.control_step)  # 20 Hz
        
        self.current_state = None
        self.desired_state = None
        
    def feedback_callback(self, msg):
        self.current_state = msg
        
    def control_step(self):
        if self.current_state is not None and self.desired_state is not None:
            # Compute error
            error = self.compute_error(self.current_state, self.desired_state)
            
            # Apply control law
            control_output = self.pid_control(error)
            
            # Publish command
            cmd_msg = JointCommand()
            cmd_msg.positions = control_output
            self.cmd_pub.publish(cmd_msg)
```

## QoS and Stability for Humanoid Control
Humanoid robots have specific requirements for control stability:

- **High frequency control**: Joint control often requires 100Hz+ update rates
- **Low latency**: Balance control requires minimal delay in sensor feedback
- **Reliable communication**: Critical for safety and stability
- **Synchronized data**: Multiple sensors may need to be synchronized

For humanoid control, typical QoS settings:
```python
# For joint control commands
control_qos = QoSProfile(
    depth=1,
    reliability=ReliabilityPolicy.RELIABLE,
    durability=QoSDurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST
)

# For high-rate sensor data (IMU, encoders)
sensor_qos = QoSProfile(
    depth=5,
    reliability=ReliabilityPolicy.BEST_EFFORT,
    durability=QoSDurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST
)
```

## Summary
This chapter covered the integration of Python AI agents with ROS 2 systems using rclpy. We explored the fundamentals of creating ROS 2 nodes, implementing publishers and subscribers, and designing perception-action pipelines. We also discussed Quality of Service parameters and their impact on humanoid control stability. In the next chapter, we'll explore Humanoid Modeling with URDF.

## Key Terms
- **rclpy**: Python client library for ROS 2
- **Publish-Subscribe**: Communication pattern for asynchronous message passing
- **QoS (Quality of Service)**: Parameters that define message delivery characteristics
- **Perception-Action Pipeline**: System that connects sensory input to motor output
- **Reliability Policy**: QoS setting determining if messages must be delivered
- **Durability Policy**: QoS setting determining message persistence
- **History Policy**: QoS setting determining how many messages to store