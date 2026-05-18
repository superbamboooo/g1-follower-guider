# AI Technical Notes

## Goal

The system turns a human-guided walkthrough into an autonomous tour capability for a G1 humanoid robot. The AI stack should let the robot answer:

- What physical places and facilities exist here?
- Which written documents explain those places?
- What does the visitor want to know right now?
- Which stop should the robot present next?
- What should the robot say, and what safety constraints apply?

## Core Modules

### 1. Human Following

The robot follows a host during the first walkthrough. In a full deployment, this module should combine:

- Person detection and re-identification.
- Depth-aware target tracking.
- Local obstacle avoidance.
- Speed and distance constraints.
- Manual override from a human operator.

The reference code does not implement low-level locomotion. It models the semantic outputs that a robotics layer would produce.

### 2. Multimodal Scene Understanding

During the walkthrough, the system should collect synchronized observations:

- Robot pose or approximate location.
- Camera frames and detected landmarks.
- Host speech or typed annotations.
- Visible signs, labels, doors, lockers, lab equipment, and safety markers.

A production system can use a vision-language model to extract landmark candidates and a speech model to transcribe the host's explanations.

### 3. Scene Memory

Scene memory stores facilities as structured landmarks:

- `id`: stable identifier.
- `name`: human-readable label.
- `aliases`: alternate names from speech, signs, or documents.
- `description`: grounded scene description.
- `location_hint`: spatial clue for the robot and visitor.
- `semantic_tags`: topics used for retrieval and planning.
- `knowledge_refs`: linked document identifiers.
- `safety_notes`: local constraints and risks.

This makes the later tour planner less dependent on raw video and more reliable for repeatable guidance.

### 4. Document Grounding

Document grounding links physical scene memory with text knowledge. Examples:

- A locker label in the scene maps to an access policy document.
- A lab entrance maps to a safety protocol.
- A public atrium maps to visitor orientation material.

The reference implementation uses simple token overlap retrieval so it can run anywhere. A production stack should replace it with embeddings, rerankers, and citations.

### 5. Visitor Intent and Tour Planning

The visitor request is converted into interests, constraints, and a time budget. The planner then chooses stops by scoring:

- Query relevance.
- Landmark importance.
- Available knowledge.
- Safety constraints.
- Estimated narration time.

The output is a tour plan with ordered stops and short evidence snippets.

### 6. Guide Dialogue

The guide dialogue module turns a plan into concise spoken narration. It should:

- Mention what the visitor is seeing.
- Connect the physical facility to the knowledge base.
- Adapt detail level to the visitor's request.
- Avoid unverified claims.
- Include safety reminders when appropriate.

## Recommended Production Models

The reference code is model-agnostic. A deployed stack can use:

- Vision-language models for frame understanding and landmark extraction.
- ASR and speaker diarization for host walkthrough narration.
- Embedding models for scene-document retrieval.
- A small intent classifier for visitor requests.
- A larger language model for final narration, constrained by retrieved evidence.

## Evaluation

Useful evaluation signals include:

- Landmark precision and recall against manually labeled facilities.
- Correctness of document links.
- Visitor question answering accuracy.
- Tour stop relevance.
- Hallucination rate in narration.
- Safety compliance during movement and speech.
