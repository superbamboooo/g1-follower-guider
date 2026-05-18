# Robot Integration Notes

## Reference Runtime Boundary

This repository provides the AI guidance layer. It expects a robot runtime to supply perception, localization, and motion services. A practical integration can expose these services through ROS 2 topics, a vendor SDK bridge, or a local HTTP service.

## Suggested Interfaces

### Perception Event

```json
{
  "timestamp": 12.4,
  "robot_pose": {"x": 1.2, "y": 4.8, "yaw": 1.57},
  "tracked_person": {"id": "host", "distance_m": 1.4},
  "detected_objects": ["locker bank", "door sign", "fire extinguisher"],
  "ocr_text": ["P-002"],
  "speech_transcript": "These lockers are assigned to project teams."
}
```

### Follow Control Command

```json
{
  "mode": "follow",
  "target_person_id": "host",
  "preferred_distance_m": 1.5,
  "max_speed_mps": 0.45,
  "stop_if_occluded": true
}
```

### Guide Action

```json
{
  "mode": "guide",
  "target_stop_id": "lab_locker_area",
  "narration": "This is the lab locker area...",
  "safety_constraints": ["do_not_block_lockers", "maintain_visitor_distance"]
}
```

## Deployment Loop

1. Start the safety supervisor and verify emergency stop.
2. Start perception, localization, and the follow controller.
3. Run the human-led walkthrough and write scene observations.
4. Convert observations into structured scene memory.
5. Link scene memory with approved site documents.
6. Start visitor interaction mode.
7. Plan and narrate the tour while the safety supervisor controls motion permissions.

## Production Replacement Points

The reference modules can be replaced incrementally:

- Replace lexical retrieval with an embedding index.
- Replace static JSON scene memory with a database or robot map layer.
- Replace CLI input with ASR and a dialogue state tracker.
- Replace text output with TTS and robot gesture commands.
- Add citations and confidence thresholds before narration.
