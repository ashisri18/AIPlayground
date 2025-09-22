import os
from pathlib import Path
from src.generators.gherkin_gen import GherkinGenerator
from src.generators.playwright_gen import PlaywrightGenerator


class AIBDDAgent:
    def __init__(self, model_name="gpt-oss:20b", project_root: Path = None):
        self.gherkin_gen = GherkinGenerator(model_name)
        self.playwright_gen = PlaywrightGenerator(model_name)

        # If no project_root is passed, fallback to current working dir
        self.project_root = project_root or Path(os.getcwd()).resolve()

    def run(
        self,
        acceptance_criteria: str,
        feature_file="add_to_cart.feature",
        test_file="test_add_to_cart.spec.js",
    ):
        # Always generate inside project root
        feature_path = self.project_root / "features" / feature_file
        test_path = self.project_root / "tests" / test_file

        # Step 1: Generate feature file
        feature_text = self.gherkin_gen.generate_feature(acceptance_criteria)
        feature_path.parent.mkdir(parents=True, exist_ok=True)
        feature_path.write_text(feature_text, encoding="utf-8")
        print(f"✅ Feature file generated at {feature_path}")

        # Step 2: Generate Playwright test file
        test_text = self.playwright_gen.generate_test(feature_text)
        test_path.parent.mkdir(parents=True, exist_ok=True)
        test_path.write_text(test_text, encoding="utf-8")
        print(f"✅ Playwright test generated at {test_path}")
