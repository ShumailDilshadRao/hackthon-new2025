import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field

class SimulationToRealTransferConfig(BaseSettings):
    """
    Configuration for sim-to-real transfer capabilities
    """
    # Simulation environment settings
    SIMULATION_ENVIRONMENT: str = Field(default="gazebo", description="Simulation environment (gazebo, isaac_sim, etc.)")
    SIMULATION_WORLD: str = Field(default="default", description="Simulation world/file to load")
    
    # Domain randomization settings
    DOMAIN_RANDOMIZATION_ENABLED: bool = Field(default=True, description="Whether domain randomization is enabled")
    DOMAIN_RANDOMIZATION_SEED: Optional[int] = Field(default=None, description="Seed for domain randomization")
    
    # Noise modeling settings
    SENSOR_NOISE_MODEL: str = Field(default="gaussian", description="Type of noise model to apply")
    ACTUATOR_NOISE_MODEL: str = Field(default="gaussian", description="Type of noise model for actuators")
    
    # Transfer parameters
    TRANSFER_TOLERANCE: float = Field(default=0.05, description="Tolerance for successful sim-to-real transfer")
    TRANSFER_VALIDATION_METRIC: str = Field(default="mse", description="Metric used for transfer validation")
    
    # Hardware interface settings
    HARDWARE_INTERFACE: str = Field(default="ros2_control", description="Hardware interface to use")
    CONTROLLER_UPDATE_RATE: int = Field(default=100, description="Controller update rate in Hz")
    
    # Safety settings
    SAFETY_MARGIN_MULTIPLIER: float = Field(default=1.5, description="Multiplier for safety margins in real world")
    
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

# Create a global instance
sim2real_config = SimulationToRealTransferConfig()

def get_sim2real_config() -> SimulationToRealTransferConfig:
    """
    Get the sim-to-real transfer configuration
    """
    return sim2real_config