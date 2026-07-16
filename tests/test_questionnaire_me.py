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

    def test_every_portion_normalizes_flexible_answer_formats(self):
        required_clauses = [
            "Begin every portion with concise answering instructions.",
            "Normalize compact answers, prose, `unsure`, `N/A`, skipped questions, accepted recommendations, and uncertain mappings into the stable question identifiers.",
            "State any uncertain mapping and ask for clarification only when it changes material applicability.",
            "If only part of a portion is answered, update the ledger and ask only the remaining active material omissions before expanding any branch.",
        ]
        for clause in required_clauses:
            with self.subTest(clause=clause):
                self.assertIn(clause, self.skill_text)

    def test_new_branches_have_material_triggers_and_a_delta_boundary(self):
        required_clauses = [
            "Add a `new` branch only for an unanswered active required decision, a direct contradiction, free text that introduces a genuinely new material requirement or branch, or material ambiguity that prevents deciding applicability.",
            "Do not create `new` branches for optional detail, repeats, or reopening a settled decision without a `revisit` trigger.",
            "Add every `new` branch visibly to the coverage map, name the answer that revealed it, and ask its questions as a small coherent delta portion.",
        ]
        for clause in required_clauses:
            with self.subTest(clause=clause):
                self.assertIn(clause, self.skill_text)

    def test_skill_has_compact_recovery_rules(self):
        required_clauses = [
            "Too little initial context: include a short `Brief` section in Portion 1.",
            "Evidence conflicts with the user's answer: surface the conflict and let the user decide.",
            "Materially ambiguous free text: state the interpretation and ask only when another interpretation changes applicability.",
            "Underlying plan changes: rebuild the affected branches and issue a delta portion containing only newly material decisions.",
        ]
        for clause in required_clauses:
            with self.subTest(clause=clause):
                self.assertIn(clause, self.skill_text)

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

    def test_readme_preserves_upstream_mit_notice(self):
        readme = README.read_text(encoding="utf-8")
        required_notice = (
            "### Third-party notice\n\n"
            "Copyright (c) Matt Pocock\n\n"
            "The upstream `grill-me` and `grilling` work is licensed under the MIT License."
        )
        self.assertIn(required_notice, readme)


if __name__ == "__main__":
    unittest.main()
