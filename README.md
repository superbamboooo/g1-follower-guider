# G1 Follower Guider

![G1 Follower Guider demo montage](assets/images/g1_follower_guider_montage.jpg)

**G1 Follower Guider** is an AI robotics project for a G1 humanoid robot that learns a physical environment while following a human host, aligns the observed facilities with written knowledge, and later performs autonomous, visitor-aware guided tours.

This project was completed at **NYU Abu Dhabi** as a research and demonstration project. It is not an official NYU Abu Dhabi product and is not a safety-certified robotics stack.

Demo media:

- [Full-resolution original demo video on Google Drive](https://drive.google.com/file/d/17o6GBnNX9ccRVPjP1QvlN7hq6pZqkJC3/view?usp=sharing)
- [Compressed repository preview](assets/video/g1-follower-guider-demo-preview.mp4)

## Demonstration Concept

The demo video shows two connected phases:

1. **Human-led following and scene learning**: the robot follows a person through the environment while the person introduces physical facilities and contextual details.
2. **Autonomous AI guidance**: after learning the scene, the robot uses its grounded scene memory and document knowledge base to answer visitor requests and introduce relevant facilities on its own.

The original full-resolution demo video is shared externally as `G1-Follower-Guider.mp4`. A repository-friendly compressed preview is included under `assets/video/`.

## AI Capabilities

- Human-aware follow mode for guided environment acquisition.
- Visual-language scene memory for mapping physical facilities to human descriptions.
- Document grounding that connects observed places, signs, and equipment to written knowledge.
- Retrieval-augmented generation for tour narration and question answering.
- Visitor-aware tour planning based on interests, time budget, and safety constraints.
- Lightweight reference implementation in Python for scene memory, retrieval, dialogue, and tour planning.

## System Architecture

![G1 Follower Guider system architecture](assets/images/system_architecture.png)

The architecture is organized as a closed-loop embodied AI pipeline:

- **Acquisition layer**: the G1 follows a human host while recording synchronized visual, spatial, OCR, and speech observations.
- **Scene-learning layer**: multimodal events are parsed into a structured scene memory graph with landmarks, aliases, route hints, and safety-local context.
- **Grounding layer**: facility documents, policies, and site knowledge are indexed and aligned with observed physical places.
- **Guidance-intelligence layer**: visitor intent, time budget, and interests drive retrieval-augmented tour planning and adaptive narration.
- **Execution layer**: dialogue, route behavior, pauses, and gestures are sent to the G1 behavior layer under a dedicated safety supervisor.

## Repository Layout

```text
assets/
  images/                    Demo frames extracted from the video
  images/system_architecture.png  Professional system architecture diagram
  video/                     Compressed public demo preview
docs/
  AI_TECHNICAL_NOTES.md      AI stack and model responsibilities
  ROBOT_INTEGRATION.md       Runtime interface notes for G1 integration
  SCENE_LEARNING_WORKFLOW.md Human-guided learning workflow
  SAFETY_AND_ETHICS.md       Operational safety notes
examples/
  observation_packet.jsonl   Example walkthrough observations
  scene_map.json             Example learned scene memory
  site_knowledge.md          Example knowledge base
src/g1_follower_guider/
  demo.py                    CLI demo
  dialogue.py                Visitor-facing guide narration
  knowledge_base.py          Simple retrieval engine
  planner.py                 Tour planning logic
  scene_memory.py            Scene memory and alignment
  schemas.py                 Shared data structures
tests/
  test_reference_stack.py    Unit tests for the reference stack
```

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
g1-follower-guider \
  --scene examples/scene_map.json \
  --knowledge examples/site_knowledge.md \
  --request "I am visiting for the first time. Show me the most important robotics facilities in five minutes."
```

You can also run the module directly:

```bash
PYTHONPATH=src python3 -m g1_follower_guider.demo \
  --scene examples/scene_map.json \
  --knowledge examples/site_knowledge.md \
  --request "What can you tell me about the lab lockers and the atrium?"
```

## Intended Integration Points

The code in this repository is a reference AI layer. A real robot deployment should connect it to:

- G1 perception streams: RGB cameras, depth, pose, odometry, and microphone input.
- A follow controller: person detection, target tracking, local path planning, and obstacle avoidance.
- A speech stack: ASR for visitor requests and TTS for spoken guidance.
- A robot middleware bridge: ROS 2, vendor SDKs, or a site-specific control service.
- A safety supervisor: geofencing, speed limits, emergency stop, and human override.

## Responsible Use

This project is designed for supervised indoor demonstrations and research prototyping. Do not deploy it in public spaces without site approval, risk assessment, privacy review, and hardware-level safety validation.
