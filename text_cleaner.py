import json
import re
from pathlib import Path


def normalize_text(raw_text: str) -> str:
    """Remove trailing spaces and collapse multiple blank lines into one."""
    lines = [line.rstrip() for line in raw_text.splitlines()]
    cleaned = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", cleaned).strip()


def extract_tasks_to_json(cleaned_text: str) -> str:
    """Extract markdown bullet items into a structured JSON list."""
    tasks = []
    for index, line in enumerate(cleaned_text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith(("- ", "* ")):
            tasks.append({
                "id": len(tasks) + 1,
                "line": index,
                "content": stripped[2:].strip(),
                "completed": False,
            })
    return json.dumps({"total_tasks": len(tasks), "items": tasks}, indent=2)


if __name__ == "__main__":
    sample_notes = """
    # Weekly Project Notes   


    - Finalize core automation scripts   
    - Review repository documentation
    * Prepare test cases for release   
    """

    clean_output = normalize_text(sample_notes)
    print("--- Cleaned Text ---")
    print(clean_output)
    print("\n--- Extracted JSON ---")
    print(extract_tasks_to_json(clean_output))
