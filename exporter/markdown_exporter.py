import os
from pathlib import Path
from datetime import datetime


def export_markdown(topic: str, script: dict, image_prompts: list, image_results: list, output_dir: str = "output") -> str:
    """
    Export project as a beautiful Markdown file for documentation/review.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = topic.lower().replace(" ", "_")[:30]
    filename = f"{output_dir}/script_{slug}_{timestamp}.md"

    lines = []
    lines.append(f"# 🎬 Clay Animation Script: {topic}")
    lines.append(f"> Dibuat: {datetime.now().strftime('%d %B %Y %H:%M')}")
    lines.append("")
    lines.append(f"**Tone Pencahayaan:** {script.get('tone_pencahayaan', '-')}")
    lines.append(f"**Estimasi Durasi:** {script.get('durasi_estimasi', '-')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Map image results by bagian
    img_map = {r.get("bagian", ""): r for r in image_results}
    prompt_map = {p.get("bagian", ""): p for p in image_prompts}

    for seg in script.get("segmen", []):
        bagian = seg.get("bagian", "")
        lines.append(f"## {bagian}")
        lines.append(f"**🎙️ Narasi:** {seg.get('narasi', '')}")
        lines.append("")
        lines.append(f"**🎨 Arahan Visual:** {seg.get('arahan_visual', '')}")
        lines.append("")
        lines.append(f"**⏱️ Durasi:** {seg.get('durasi_detik', '?')} detik")
        lines.append("")

        # Image prompt
        if bagian in prompt_map:
            lines.append("**🖼️ Image Prompt:**")
            lines.append(f"> {prompt_map[bagian].get('image_prompt', '')}")
            lines.append("")

        # Generated image
        if bagian in img_map and img_map[bagian].get("local_path"):
            rel_path = img_map[bagian]["local_path"]
            lines.append(f"**📸 Generated Image:** `{rel_path}`")
            lines.append("")

        lines.append("---")
        lines.append("")

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return filename
