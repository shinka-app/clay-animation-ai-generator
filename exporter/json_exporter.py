import json
import os
from pathlib import Path
from datetime import datetime


def export_full_project(topic: str, script: dict, image_prompts: list, image_results: list, output_dir: str = "output") -> str:
    """
    Export the full clay animation project as a single JSON file.
    Returns the output file path.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = topic.lower().replace(" ", "_")[:30]
    filename = f"{output_dir}/project_{slug}_{timestamp}.json"

    project = {
        "metadata": {
            "topik": topic,
            "dibuat_pada": datetime.now().isoformat(),
            "generator": "Clay Animation AI Video Generator",
            "version": "1.0.0",
        },
        "skrip": script,
        "image_prompts": image_prompts,
        "image_results": [
            {
                "bagian": r.get("bagian"),
                "narasi": r.get("narasi_id"),
                "local_path": r.get("local_path"),
                "prompt_used": r.get("image_prompt"),
            }
            for r in image_results
        ],
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(project, f, ensure_ascii=False, indent=2)

    return filename
