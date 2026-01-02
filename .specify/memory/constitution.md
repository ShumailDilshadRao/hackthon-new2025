<!-- SYNC IMPACT REPORT
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: Core Principles (6), Standards, Deliverables, Constraints, Success Criteria, Governance
Removed sections: N/A
Templates requiring updates: 
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated  
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ✅ reviewed
- README.md ⚠ pending
Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Course Book Constitution

## Core Principles

### Embodied Intelligence
Intelligence emerges from body–control–environment interaction. All content and examples must emphasize the integration of perception, cognition, and action in physical systems. Theoretical concepts must be grounded in real-world robotic applications.

### High-Fidelity Simulation
Accurate physics, domain randomization, and sim2real transfer are essential for developing robust robotic systems. All simulation approaches must prioritize physical accuracy and realistic environmental modeling to ensure effective transfer to real-world applications.

### Humanoid Control Systems
Whole-body control, locomotion, manipulation, and feedback loops form the foundation of humanoid robotics. Content must cover comprehensive control strategies that integrate multiple subsystems for coordinated behavior.

### ROS 2 Reliability
Determinism, DDS communication, lifecycle management, and fault tolerance are critical for production robotic systems. All implementations must follow ROS 2 best practices for reliable, maintainable robotic applications.

### Safety by Design
Compliance with ISO 10218, ISO/TS 15066, and IEC 61508 standards is mandatory for all robotic systems. Safety considerations must be integrated from the initial design phase through implementation and deployment.

### Technical Accuracy
All claims must be source-verifiable and based on peer-reviewed research. Content must maintain the highest standards of technical correctness with proper citations and evidence-based approaches.

## Standards

### Accuracy
All claims must be source-verifiable through peer-reviewed literature, technical documentation, or established industry practices.

### Sources
At least 60% of content must be based on peer-reviewed sources from IEEE, academic journals, or conferences. Remaining content must come from reputable technical sources.

### Citations
All sources must follow APA style with chapter-level references. Each claim requiring attribution must include proper citation to original research or documentation.

### Reproducibility
All examples, code snippets, and simulation environments must be reproducible using open-source tools, simulators, and ROS 2 packages.

### Originality
Content must maintain 0% plagiarism tolerance. All material must be original or properly attributed with clear indication of sources.

## Deliverables

### Book
The course book must be built using Docusaurus with Markdown/MDX content and deployed via GitHub Pages for public access.

### RAG Chatbot
An embedded chatbot with book-scoped answers only, supporting user-selected text querying using OpenAI Agents/ChatKit + FastAPI, backed by Neon Serverless Postgres and Qdrant Cloud.

## Constraints

### Audience
Content must be targeted at graduate-level robotics/AI students with appropriate depth and technical rigor.

### Readability
Content must maintain Flesch-Kincaid Grade level 11–13 to ensure accessibility while preserving technical depth.

### Visuals
Content must prioritize system diagrams over decorative visuals to enhance understanding of technical concepts.

## Success Criteria

### Deployment
The system must deploy without errors and maintain stable operation on GitHub Pages with the embedded RAG chatbot.

### Technical Verification
All technical content must be verified for correctness by domain experts and tested for accuracy.

### RAG Functionality
The chatbot must provide fully functional, citation-aware responses based on the course book content.

## Governance

This constitution governs all development and content creation for the Physical AI & Humanoid Robotics Course Book project. All contributions must comply with these principles and standards. Amendments to this constitution require documentation of changes, approval from project maintainers, and a migration plan for existing content.

All pull requests and reviews must verify compliance with these principles. Complexity must be justified with clear educational value. Use this constitution as the primary guidance for all development decisions.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01