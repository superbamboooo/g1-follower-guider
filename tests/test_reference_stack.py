from pathlib import Path
import unittest

from g1_follower_guider import GuideDialogue, KnowledgeBase, SceneMemory, TourPlanner, VisitorRequest


ROOT = Path(__file__).resolve().parents[1]


class ReferenceStackTest(unittest.TestCase):
    def test_scene_memory_loads_landmarks(self) -> None:
        memory = SceneMemory.from_json(ROOT / "examples" / "scene_map.json")
        self.assertGreaterEqual(len(memory.landmarks), 3)
        self.assertEqual(memory.landmarks[0].name, "Atrium Glass Entry")

    def test_planner_grounds_visitor_request(self) -> None:
        memory = SceneMemory.from_json(ROOT / "examples" / "scene_map.json")
        knowledge = KnowledgeBase.from_markdown(ROOT / "examples" / "site_knowledge.md")
        planner = TourPlanner(memory, knowledge)

        plan = planner.plan(
            VisitorRequest(
                utterance="Show me the lab lockers and explain visitor safety.",
                interests=("storage", "safety"),
                time_budget_minutes=5,
            )
        )

        self.assertTrue(plan.stops)
        rendered = GuideDialogue().render_plan(plan)
        self.assertIn("G1 Follower Guider", rendered)
        self.assertIn("Safety note", rendered)


if __name__ == "__main__":
    unittest.main()
