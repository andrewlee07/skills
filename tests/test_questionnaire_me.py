from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/productivity/questionnaire-me/SKILL.md"
OPENAI_YAML = ROOT / "skills/productivity/questionnaire-me/agents/openai.yaml"
README = ROOT / "README.md"


class QuestionnaireMeContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL.read_text(encoding="utf-8")

    def test_skill_has_portable_frontmatter(self):
        match = re.match(r"\A---\n(.*?)\n---\n", self.skill_text, re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md needs YAML frontmatter")
        frontmatter = match.group(1)
        self.assertIn("name: questionnaire-me", frontmatter)
        self.assertRegex(frontmatter, r"(?m)^description: Use when ")
        self.assertNotRegex(frontmatter, r"(?m)^(allowed-tools|context|disable-model-invocation):")

    def test_skill_encodes_coverage_and_portioning(self):
        required = [
            "coverage map",
            "15–25",
            "stable",
            "settled",
            "active",
            "inactive",
            "pending",
            "revisit",
            "new",
        ]
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill_text)

    def test_skill_encodes_conditional_state_changes(self):
        for phrase in ["activate", "deactivate", "recompute", "provisionally"]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill_text)

    def test_skill_requires_divergent_thinking_and_materiality(self):
        for phrase in [
            "different directions",
            "counterfactual",
            "second-order",
            "material",
            "reversible implementation details",
        ]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill_text)

    def test_skill_stops_before_implementation(self):
        self.assertIn("Do not implement", self.skill_text)
        self.assertIn("separate explicit request", self.skill_text)

    def test_codex_metadata_exists(self):
        metadata = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "Questionnaire Me"', metadata)
        self.assertIn("$questionnaire-me", metadata)

    def test_readme_documents_both_global_installs(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("-a codex", readme)
        self.assertIn("-a claude-code", readme)
        self.assertIn("--skill questionnaire-me", readme)


if __name__ == "__main__":
    unittest.main()
