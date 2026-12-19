
import yaml
from pathlib import Path


def load_scenarios(folder="scenarios"):
    scenarios = []

    for file_path in Path(folder).rglob("*.yaml"):
        with open(file_path, "r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

            if data:
                scenarios.append(data)

    return scenarios
