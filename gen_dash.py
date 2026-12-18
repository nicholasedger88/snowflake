
import json
import random
from datetime import datetime
from pathlib import Path

# Configuration
TEMPLATE = Path("git_workspace_test.dash")
OUTPUT_DIR = Path("dashboards")
NUM_FILES = 10

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with TEMPLATE.open() as f:
    template = json.load(f)

adjectives = ["blue", "silver", "golden", "quiet", "bright"]
nouns = ["river", "forest", "mountain", "ocean", "cloud"]

for i in range(NUM_FILES):
    name = f"{random.choice(adjectives)}_{random.choice(nouns)}"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    filename = f"{name}_{timestamp}.dash"
    filepath = OUTPUT_DIR / filename

    with filepath.open("w") as f:
        json.dump(template, f, indent=2)

    print(f"Created: {filepath}")

print(f"\nGenerated {NUM_FILES} dashboards.")
