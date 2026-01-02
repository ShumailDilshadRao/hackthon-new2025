---
id: 1
title: Create Project Constitution
stage: constitution
date_iso: 2026-01-01
surface: agent
model: Qwen Code
feature: Physical AI & Humanoid Robotics Course Book
branch: main
user: AL-RAHEEM TECH
command: /sp.constitution
labels:
  - constitution
  - physical-ai
  - humanoid-robotics
  - course-book
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
  - history/prompts/constitution/1-create-project-constitution.constitution.prompt.md
tests_yaml: []
---

# Create Project Constitution

## Prompt Text

```
Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.

Project:
Physical AI & Humanoid Robotics Course Book

Objective:
Create an AI-authored, production-ready course book on Physical AI and Humanoid Robotics using Claude Code and Spec-Kit Plus, deployed via Docusaurus → GitHub Pages, with an embedded RAG chatbot for interactive learning.

Core Principles

Embodied Intelligence – Intelligence emerges from body–control–environment interaction.

High-Fidelity Simulation – Accurate physics, domain randomization, sim2real transfer.

Humanoid Control Systems – Whole-body control, locomotion, manipulation, feedback loops.

ROS 2 Reliability – Determinism, DDS, lifecycle management, fault tolerance.

Safety by Design – ISO 10218, ISO/TS 15066, IEC 61508 compliance.

Standards

Accuracy: All claims must be source-verifiable

Sources: ≥60% peer-reviewed (IEEE, journals, conferences)

Citations: APA style, chapter-level references

Reproducibility: Open-source simulators, ROS 2 packages

Originality: 0% plagiarism tolerance

Deliverables

Book: Docusaurus (Markdown/MDX), GitHub Pages deployment

RAG Chatbot:

Book-scoped answers only

User-selected text querying

OpenAI Agents/ChatKit + FastAPI

Neon Serverless Postgres + Qdrant Cloud

Constraints

Graduate-level robotics/AI audience

Flesch-Kincaid Grade 11–13

System diagrams over decorative visuals

Success Criteria

Error-free deployment

Verified technical correctness

Fully functional, citation-aware RAG chatbot
```

## Response Text

Created a comprehensive constitution for the Physical AI & Humanoid Robotics Course Book project, incorporating all specified principles, standards, deliverables, constraints, and success criteria. The constitution includes:

- Six core principles: Embodied Intelligence, High-Fidelity Simulation, Humanoid Control Systems, ROS 2 Reliability, Safety by Design, and Technical Accuracy
- Standards for accuracy, sources, citations, reproducibility, and originality
- Clear definitions of deliverables (book and RAG chatbot)
- Project constraints and success criteria
- Governance section with amendment procedures
- Sync Impact Report documenting the changes made

The constitution was created at `.specify/memory/constitution.md` and key templates were reviewed for alignment.

## Outcome

Successfully created the project constitution file with all required elements. The constitution reflects the specific needs of the Physical AI & Humanoid Robotics Course Book project and establishes clear governance for future development.

## Evaluation

The constitution has been created with all specified elements and follows the required structure. All principles from the user input have been incorporated, along with standards, deliverables, constraints, and success criteria. The file is ready for use in governing the project development.