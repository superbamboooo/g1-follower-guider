# Scene Learning Workflow

## Phase 1: Human-Led Following

The robot follows a host through the environment. The host introduces relevant facilities, and the robot records observations. The host acts as a semantic anchor: they decide what matters, provide names for places, and explain how physical objects relate to documentation.

Recommended observation packet:

```json
{
  "timestamp": "00:01:24",
  "pose_hint": "near lab lockers",
  "visible_objects": ["locker bank", "door sign", "fire extinguisher"],
  "host_notes": "These lockers are assigned to project teams and connect to access policy P-002.",
  "candidate_landmarks": ["team lockers", "equipment access area"]
}
```

## Phase 2: Scene-Document Alignment

After the walkthrough, scene landmarks are aligned with a knowledge base. The system should preserve both sources:

- The physical scene tells the robot what exists and where it is.
- The documents tell the robot what the facility means, how it is used, and what policy applies.

Every tour statement should ideally trace back to either a scene observation, a document passage, or both.

## Phase 3: Autonomous AI Guidance

During autonomous guidance, the visitor asks for a tour or asks a question. The robot should:

1. Parse the visitor request.
2. Retrieve relevant landmarks and document passages.
3. Plan a safe and useful stop sequence.
4. Present concise narration.
5. Ask follow-up questions when intent is ambiguous.

## Data Boundary

The demo frames in this repository are visual documentation only. They are not a full dataset. Any production dataset should follow site privacy rules, retain only approved media, and redact people or sensitive information when required.
