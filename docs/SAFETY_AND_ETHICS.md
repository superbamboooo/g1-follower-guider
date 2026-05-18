# Safety and Ethics

## Safety Scope

This repository contains a reference AI layer, not a certified navigation or locomotion stack. A real G1 deployment needs independent safety validation before operating around visitors.

Minimum deployment controls:

- Human operator present during public demonstrations.
- Speed and distance limits for following and guiding.
- Emergency stop that overrides all AI behavior.
- Geofenced operating area.
- Collision avoidance tested on the physical site.
- Clear visitor consent for recording or interaction.

## Privacy

The scene-learning phase may collect video, speech, and location context. Treat this as sensitive data:

- Inform participants when recording is active.
- Avoid storing unnecessary faces, voices, or identity information.
- Use approved retention policies.
- Redact or blur sensitive material before public release.

## Knowledge Reliability

The robot should not invent facility rules or safety claims. Tour narration should be grounded in approved documents or verified host explanations. If confidence is low, the robot should say that it does not know and refer the visitor to a human host.

## Institutional Note

This project was completed at NYU Abu Dhabi as a research and demonstration project. The repository does not imply endorsement, certification, or production approval by NYU Abu Dhabi.
