---
title: Chapter 2 - Language-Driven Planning
description: Understanding LLM task decomposition and natural language to ROS 2 actions
sidebar_position: 3
---

# Chapter 2: Language-Driven Planning

## Learning Objectives
- Understand Large Language Model (LLM) task decomposition for robotic actions
- Convert natural language goals into ROS 2 action plans
- Implement planning and execution loops for language-driven tasks
- Design systems that bridge high-level language commands to low-level robot actions
- Understand the challenges and solutions in language-to-action mapping
- Evaluate the effectiveness of language-driven planning systems

## Introduction
Language-driven planning represents a critical component of Vision-Language-Action (VLA) systems, enabling robots to understand high-level natural language commands and translate them into executable action plans. This capability is fundamental to creating intuitive human-robot interaction, where users can communicate with robots using natural language rather than complex programming interfaces.

The challenge in language-driven planning lies in bridging the gap between the abstract, often ambiguous nature of natural language and the precise, structured requirements of robotic action execution. This requires sophisticated natural language understanding, task decomposition, and planning capabilities that can handle the complexities of real-world environments.

## LLM Task Decomposition

### Task Decomposition Fundamentals
Large Language Models can decompose complex tasks into simpler, executable subtasks:
- **Hierarchical decomposition**: Breaking tasks into high-level and low-level components
- **Sequential planning**: Ordering subtasks in a logical sequence
- **Dependency management**: Identifying prerequisites and interdependencies
- **Resource allocation**: Determining which resources are needed for each subtask

### Example Task Decomposition
Consider the command "Go to the kitchen, pick up the red cup, and bring it to the living room":

**LLM Decomposition:**
1. **Navigate to kitchen**
   - Identify kitchen location
   - Plan navigation path
   - Execute navigation
2. **Identify red cup**
   - Activate perception system
   - Detect objects in environment
   - Identify red cup among objects
3. **Grasp red cup**
   - Plan manipulation trajectory
   - Execute grasping action
   - Verify grasp success
4. **Navigate to living room**
   - Identify living room location
   - Plan navigation path
   - Execute navigation
5. **Place cup**
   - Identify placement location
   - Execute placement action

### LLM Capabilities for Task Decomposition
Modern LLMs excel at task decomposition because they:
- **Understand context**: Can interpret commands in environmental context
- **Handle ambiguity**: Can ask for clarification or make reasonable assumptions
- **Maintain state**: Can track progress through multi-step tasks
- **Adapt to feedback**: Can modify plans based on execution results

## Natural Language to ROS 2 Actions

### ROS 2 Action Architecture
ROS 2 provides a robust framework for long-running tasks:
- **Action servers**: Execute tasks and provide feedback
- **Action clients**: Send goals and receive results
- **Feedback mechanism**: Continuous status updates during execution
- **Goal preemption**: Ability to cancel or modify ongoing tasks

### Mapping Language to Actions
The process of mapping natural language to ROS 2 actions involves:
1. **Intent recognition**: Identifying the overall goal
2. **Entity extraction**: Identifying objects, locations, and parameters
3. **Action selection**: Choosing appropriate ROS 2 actions
4. **Parameter mapping**: Converting language concepts to action parameters

### Example Mapping Process
```python
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from example_interfaces.action import Fibonacci  # Example action

class LanguageToActionMapper(Node):
    def __init__(self):
        super().__init__('language_to_action_mapper')
        
        # Action clients for different capabilities
        self.nav_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        # Add other action clients as needed
        
    def parse_command(self, natural_language_command):
        """
        Parse natural language command and return structured action plan
        """
        # This would typically involve calling an LLM or NLP system
        # For this example, we'll use simple parsing
        
        command = natural_language_command.lower()
        
        if "go to" in command:
            location = self.extract_location(command)
            return {
                "action_type": "navigation",
                "target_location": location
            }
        elif "pick up" in command or "grasp" in command:
            object_name = self.extract_object(command)
            return {
                "action_type": "manipulation",
                "action": "grasp",
                "target_object": object_name
            }
        elif "bring" in command and "to" in command:
            parts = command.split("to")
            object_name = self.extract_object(parts[0])
            location = self.extract_location(parts[1])
            return {
                "action_type": "delivery",
                "target_object": object_name,
                "destination": location
            }
        
        return None
    
    def extract_location(self, command):
        """
        Extract location from command (simplified)
        """
        # In practice, this would use more sophisticated NLP
        if "kitchen" in command:
            return "kitchen"
        elif "living room" in command:
            return "living_room"
        elif "bedroom" in command:
            return "bedroom"
        else:
            # Could use LLM to interpret more complex location descriptions
            return "unknown"
    
    def extract_object(self, command):
        """
        Extract object from command (simplified)
        """
        # In practice, this would use more sophisticated NLP
        if "cup" in command:
            return "cup"
        elif "book" in command:
            return "book"
        elif "bottle" in command:
            return "bottle"
        else:
            return "unknown"
    
    def execute_action_plan(self, action_plan):
        """
        Execute the structured action plan
        """
        if action_plan["action_type"] == "navigation":
            return self.execute_navigation(action_plan["target_location"])
        elif action_plan["action_type"] == "manipulation":
            return self.execute_manipulation(action_plan)
        elif action_plan["action_type"] == "delivery":
            return self.execute_delivery(action_plan)
    
    def execute_navigation(self, location):
        """
        Execute navigation to specified location
        """
        # Wait for action server
        self.nav_client.wait_for_server()
        
        # Create goal
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = self.get_pose_for_location(location)
        
        # Send goal
        future = self.nav_client.send_goal_async(goal_msg)
        return future
    
    def get_pose_for_location(self, location):
        """
        Get predefined pose for location (in practice, this would come from map)
        """
        # This would typically come from a semantic map
        poses = {
            "kitchen": PoseStamped(),  # Predefined pose
            "living_room": PoseStamped(),
            "bedroom": PoseStamped()
        }
        return poses.get(location, PoseStamped())
```

## Planning and Execution Loops

### Hierarchical Task Networks (HTN)
HTN planning decomposes high-level tasks into primitive actions:
- **High-level methods**: Define how to achieve abstract tasks
- **Primitive tasks**: Actions that can be directly executed
- **State tracking**: Monitor progress and handle failures

### Execution Monitoring
Effective language-driven planning requires continuous monitoring:
- **Progress tracking**: Verify that actions are proceeding as expected
- **Failure detection**: Identify when actions fail or get stuck
- **Plan adaptation**: Modify plans based on execution results
- **Human feedback**: Incorporate human corrections and guidance

### Example Planning and Execution Loop
```python
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from std_msgs.msg import String
from geometry_msgs.msg import Pose
import asyncio
import json

class LanguageDrivenPlanner(Node):
    def __init__(self):
        super().__init__('language_driven_planner')
        
        # Publishers and subscribers
        self.status_pub = self.create_publisher(String, 'planner_status', 10)
        self.command_sub = self.create_subscription(
            String, 'natural_language_command', self.command_callback, 10)
        
        # Internal state
        self.current_plan = []
        self.current_step = 0
        self.plan_in_progress = False
        
        # Action clients for different capabilities
        self.navigation_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        # Add other clients as needed
        
    def command_callback(self, msg):
        """
        Handle incoming natural language commands
        """
        command = msg.data
        
        # Use LLM to decompose command into action plan
        plan = self.decompose_command_with_llm(command)
        
        if plan:
            self.execute_plan(plan)
    
    def decompose_command_with_llm(self, command):
        """
        Use LLM to decompose command into structured plan
        """
        # This would call an actual LLM API in practice
        # For this example, we'll simulate the LLM response
        
        # Simulated LLM response for "Go to kitchen and pick up red cup"
        if "kitchen" in command and ("pick up" in command or "grasp" in command):
            return [
                {
                    "action": "navigate",
                    "target": "kitchen",
                    "description": "Navigate to kitchen"
                },
                {
                    "action": "detect_object",
                    "object_type": "cup",
                    "color": "red",
                    "description": "Detect red cup"
                },
                {
                    "action": "grasp_object",
                    "object_id": "detected_cup_id",
                    "description": "Grasp the detected red cup"
                }
            ]
        return []
    
    async def execute_plan(self, plan):
        """
        Execute the action plan step by step
        """
        if self.plan_in_progress:
            self.get_logger().warn("Plan already in progress, ignoring new command")
            return
        
        self.plan_in_progress = True
        self.current_plan = plan
        self.current_step = 0
        
        while self.current_step < len(self.current_plan):
            step = self.current_plan[self.current_step]
            
            # Update status
            status_msg = String()
            status_msg.data = f"Executing: {step['description']} (Step {self.current_step + 1}/{len(self.current_plan)})"
            self.status_pub.publish(status_msg)
            
            # Execute the step
            success = await self.execute_plan_step(step)
            
            if not success:
                self.get_logger().error(f"Failed to execute step: {step}")
                # Could implement recovery strategies here
                break
            
            self.current_step += 1
        
        self.plan_in_progress = False
        
        # Publish completion status
        status_msg = String()
        status_msg.data = "Plan completed" if self.current_step == len(self.current_plan) else "Plan failed"
        self.status_pub.publish(status_msg)
    
    async def execute_plan_step(self, step):
        """
        Execute a single step of the plan
        """
        action = step["action"]
        
        if action == "navigate":
            return await self.execute_navigation_step(step)
        elif action == "detect_object":
            return await self.execute_detection_step(step)
        elif action == "grasp_object":
            return await self.execute_grasp_step(step)
        else:
            self.get_logger().error(f"Unknown action: {action}")
            return False
    
    async def execute_navigation_step(self, step):
        """
        Execute navigation step
        """
        target = step["target"]
        
        # Wait for navigation server
        self.navigation_client.wait_for_server()
        
        # Create and send navigation goal
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = self.get_pose_for_location(target)
        
        # Send goal and wait for result
        goal_handle = await self.navigation_client.send_goal_async(goal_msg)
        result = await goal_handle.get_result_async()
        
        return result.result.success if result.result else False
    
    async def execute_detection_step(self, step):
        """
        Execute object detection step
        """
        # This would call perception services
        # For simulation, we'll return success
        return True
    
    async def execute_grasp_step(self, step):
        """
        Execute grasping step
        """
        # This would call manipulation services
        # For simulation, we'll return success
        return True
    
    def get_pose_for_location(self, location):
        """
        Get predefined pose for location
        """
        # In practice, this would come from semantic map
        return Pose()
```

## Challenges in Language-Driven Planning

### Ambiguity Resolution
Natural language is inherently ambiguous:
- **Spatial references**: "Over there" - where exactly?
- **Object references**: "That one" - which object?
- **Temporal references**: "Do it quickly" - how quickly?
- **Context dependence**: Commands depend on current situation

### Grounding Language in Reality
Connecting language to physical reality:
- **Symbol grounding**: Connecting words to physical objects
- **Spatial reasoning**: Understanding locations and relationships
- **Physical constraints**: Understanding what's possible
- **Common sense**: Applying real-world knowledge

### Handling Failures
Robust systems must handle failures gracefully:
- **Action failures**: When actions don't succeed as expected
- **Perception failures**: When sensors don't detect expected objects
- **Communication failures**: When language understanding fails
- **Recovery strategies**: How to recover from failures

### Real-Time Constraints
Language-driven planning must work within real-time constraints:
- **Response time**: Humans expect timely responses
- **Execution speed**: Actions must complete in reasonable time
- **Interruptibility**: Plans must be modifiable during execution
- **Resource management**: Efficient use of computational resources

## Integration with VLA Systems

### Vision Integration
Language-driven planning connects with vision systems:
- **Object recognition**: Identifying objects mentioned in commands
- **Scene understanding**: Understanding spatial relationships
- **Active perception**: Requesting specific information when needed
- **Visual feedback**: Confirming successful actions

### Action Integration
Connecting language plans to robot actions:
- **Behavior libraries**: Predefined action sequences
- **Motion planning**: Generating trajectories for actions
- **Control systems**: Executing low-level commands
- **Safety systems**: Ensuring safe action execution

### Feedback Loops
Creating effective feedback mechanisms:
- **Progress reporting**: Informing humans of plan progress
- **Clarification requests**: Asking for clarification when needed
- **Failure reporting**: Communicating when plans fail
- **Success confirmation**: Confirming successful completion

## Evaluation Metrics

### Task Success Metrics
- **Success rate**: Percentage of tasks completed successfully
- **Task completion time**: Time to complete tasks
- **Efficiency**: Ratio of actual to optimal path/action
- **Resource usage**: Computational and energy resources used

### Language Understanding Metrics
- **Intent accuracy**: Correctly identifying user intent
- **Entity extraction**: Correctly identifying objects and locations
- **Ambiguity resolution**: Successfully resolving ambiguous references
- **Context awareness**: Understanding commands in context

### User Experience Metrics
- **Naturalness**: How natural the interaction feels
- **Efficiency**: How efficiently users can communicate tasks
- **Learnability**: How easy it is to learn the system
- **Satisfaction**: User satisfaction with the system

## Advanced Techniques

### Prompt Engineering for Planning
Optimizing LLM prompts for task decomposition:
- **Few-shot learning**: Providing examples of task decomposition
- **Chain-of-thought reasoning**: Encouraging step-by-step reasoning
- **Verification prompts**: Asking LLMs to verify their plans
- **Error correction**: Teaching LLMs to identify and correct errors

### Multi-Modal Planning
Incorporating multiple sensory modalities:
- **Vision-language integration**: Combining visual and linguistic information
- **Spatial reasoning**: Understanding 3D spatial relationships
- **Temporal reasoning**: Understanding sequences and timing
- **Physical reasoning**: Understanding object properties and physics

### Learning from Interaction
Improving planning through interaction:
- **Reinforcement learning**: Learning from successful/unsuccessful attempts
- **Interactive learning**: Learning from human corrections
- **Transfer learning**: Applying knowledge from similar tasks
- **Meta-learning**: Learning to learn new tasks quickly

## Implementation Considerations

### System Architecture
Designing effective language-driven planning systems:
- **Modular design**: Separating language understanding from action execution
- **Scalability**: Handling increasing numbers of capabilities
- **Maintainability**: Easy to update and modify
- **Safety**: Ensuring safe operation in all conditions

### Performance Optimization
Optimizing for real-world performance:
- **Latency reduction**: Minimizing response times
- **Throughput optimization**: Handling multiple requests efficiently
- **Resource management**: Efficient use of computational resources
- **Caching**: Storing frequently used plans and information

## Summary
This chapter explored language-driven planning in VLA systems, focusing on LLM task decomposition and the conversion of natural language to ROS 2 actions. We covered planning and execution loops, challenges in language understanding, and integration with VLA systems. Language-driven planning enables intuitive human-robot interaction by bridging natural language commands to executable robot actions. In the next chapter, we'll explore the capstone project: creating an end-to-end autonomous humanoid system.

## Key Terms
- **LLM**: Large Language Model for natural language processing
- **Task Decomposition**: Breaking complex tasks into simpler subtasks
- **Language-Driven Planning**: Planning based on natural language commands
- **Action Server**: ROS 2 component for executing long-running tasks
- **HTN Planning**: Hierarchical Task Network planning
- **Symbol Grounding**: Connecting language symbols to physical reality
- **Chain-of-Thought Reasoning**: Step-by-step reasoning process
- **Multi-Modal Planning**: Planning using multiple sensory modalities