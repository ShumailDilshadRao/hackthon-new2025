import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime
import json

def setup_logging(log_level: str = "INFO", log_file: str = None):
    """
    Configure logging infrastructure with safety monitoring
    """
    # Create logs directory if it doesn't exist
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    # Define the log format with safety monitoring information
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s'
    )
    
    # Create the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # Clear any existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)
    root_logger.addHandler(console_handler)
    
    # File handler with rotation
    if log_file is None:
        log_file = logs_dir / f"app_{datetime.now().strftime('%Y%m%d')}.log"
    
    file_handler = RotatingFileHandler(
        log_file, 
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(log_format)
    root_logger.addHandler(file_handler)
    
    # Set specific log levels for sensitive modules
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("qdrant_client").setLevel(logging.INFO)
    logging.getLogger("openai").setLevel(logging.INFO)
    logging.getLogger("uvicorn").setLevel(logging.INFO)
    
    return root_logger

def log_safety_event(event_type: str, details: dict, level: str = "WARNING"):
    """
    Log safety-related events with special monitoring
    """
    logger = logging.getLogger("safety")
    
    safety_log = {
        "event_type": event_type,
        "timestamp": datetime.now().isoformat(),
        "details": details,
        "level": level
    }
    
    getattr(logger, level.lower())(json.dumps(safety_log))

def get_logger(name: str):
    """
    Get a named logger with safety monitoring
    """
    return logging.getLogger(name)

# Initialize the logging system
logger = setup_logging()