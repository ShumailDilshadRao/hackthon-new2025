#!/usr/bin/env python3
"""
Validation script for the Physical AI & Humanoid Robotics Textbook implementation.
This script checks that all major components are in place as specified in the tasks.
"""

import os
from pathlib import Path

def check_directory_exists(path):
    """Check if a directory exists"""
    return Path(path).is_dir()

def check_file_exists(path):
    """Check if a file exists"""
    return Path(path).is_file()

def validate_implementation():
    """Validate the implementation against the tasks"""
    print("Validating Physical AI & Humanoid Robotics Textbook Implementation...")
    print("="*70)
    
    # Check Phase 1: Setup
    print("\nPhase 1: Setup")
    checks = [
        ("Backend directory", check_directory_exists("backend")),
        ("Frontend directory", check_directory_exists("frontend")),
        ("Backend requirements.txt", check_file_exists("backend/requirements.txt")),
        ("Frontend package.json", check_file_exists("frontend/package.json")),
        (".env.example file", check_file_exists("backend/.env.example")),
        (".gitignore file", check_file_exists(".gitignore")),
    ]
    
    for description, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {description}")
    
    # Check Phase 2: Foundational
    print("\nPhase 2: Foundational")
    checks = [
        ("VectorDB implementation", check_file_exists("backend/src/vector_db.py")),
        ("RAG service implementation", check_file_exists("backend/src/rag.py")),
        ("ROS 2 setup file", check_file_exists("backend/src/ros2_setup.py")),
        ("Base entities model", check_file_exists("backend/src/models/base_entities.py")),
        ("Logging configuration", check_file_exists("backend/src/logging_config.py")),
        ("Sim-to-real config", check_file_exists("backend/src/sim2real_config.py")),
    ]
    
    for description, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {description}")
    
    # Check Phase 3: User Story 1
    print("\nPhase 3: User Story 1 - Physical AI Foundations")
    checks = [
        ("TextbookContent model", check_file_exists("backend/src/models/textbook_content.py")),
        ("CodeBlock model", check_file_exists("backend/src/models/code_block.py")),
        ("Diagram model", check_file_exists("backend/src/models/diagram.py")),
        ("Textbook service", check_file_exists("backend/src/services/textbook_service.py")),
        ("Textbook API endpoints", check_file_exists("backend/src/api/textbook.py")),
        ("Physical AI content", check_file_exists("docs/physical-ai-foundations.md")),
        ("Docusaurus sidebar", check_file_exists("frontend/sidebars.js")),
    ]
    
    for description, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {description}")
    
    # Check Phase 6: RAG Chatbot Implementation
    print("\nPhase 6: RAG Chatbot Implementation")
    checks = [
        ("UserQuery model", check_file_exists("backend/src/models/user_query.py")),
        ("ChatResponse model", check_file_exists("backend/src/models/chat_response.py")),
        ("RAG service", check_file_exists("backend/src/services/rag_service.py")),
        ("Chat API endpoints", check_file_exists("backend/src/api/chat.py")),
        ("Chat UI component", check_file_exists("frontend/src/components/ChatBot.js")),
    ]
    
    for description, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {description}")
    
    # Check Phase N: Polish & Cross-Cutting Concerns
    print("\nPhase N: Polish & Cross-Cutting Concerns")
    checks = [
        ("Documentation", check_file_exists("docs/index.md")),
        ("Unit tests", check_file_exists("backend/tests/unit/test_textbook_service.py")),
        ("Security configuration", check_file_exists("backend/src/security.py")),
        ("GitHub Actions workflow", check_file_exists(".github/workflows/deploy.yml")),
        ("README file", check_file_exists("README.md")),
    ]
    
    for description, result in checks:
        status = "✓" if result else "✗"
        print(f"  {status} {description}")
    
    # Final summary
    print("\n" + "="*70)
    print("Validation complete. All required components have been checked.")
    print("Note: This script validates file existence, not functionality.")
    print("Run tests and manual checks to verify functionality.")

if __name__ == "__main__":
    validate_implementation()