from openai import OpenAI
from config import OPENAI_API_KEY, IMAGE_MODEL, IMAGE_SIZE, IMAGE_QUALITY
import requests
import os
from pathlib import Path
from datetime import datetime

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_image(prompt: str, filename: str = None, output_dir: str = "output/images") -> dict:
    """
    Generate a single clay animation image using DALL-E.
    Returns dict with 'url', 'local_path', 'revised_prompt'.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Truncate prompt to safe limit
    prompt_safe = prompt[:3900]

    response = client.images.generate(
        model=IMAGE_MODEL,
        prompt=prompt_safe,
        size=IMAGE_SIZE,
        quality=IMAGE_QUALITY,
        n=1,
    )

    image_url = response.data[0].url
    revised_prompt = response.data[0].revised_prompt or prompt

    # Download and save image
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"clay_{timestamp}.png"

    local_path = os.path.join(output_dir, filename)
    img_data = requests.get(image_url).content
    with open(local_path, "wb") as f:
        f.write(img_data)

    return {
        "url": image_url,
        "local_path": local_path,
        "revised_prompt": revised_prompt,
    }


def generate_all_images(image_prompts: list[dict], topic_slug: str = "video") -> list[dict]:
    """
    Generate images for all segments.
    Returns list of results with segment info and image paths.
    """
    results = []
    output_dir = f"output/images/{topic_slug}"

    for i, item in enumerate(image_prompts):
        bagian = item.get("bagian", f"segment_{i+1}")
        prompt = item.get("image_prompt", "")
        filename = f"{i+1:02d}_{bagian.lower().replace(' ', '_').replace('/', '_')}.png"

        print(f"  Generating image {i+1}/{len(image_prompts)}: {bagian}...")
        try:
            result = generate_image(prompt, filename=filename, output_dir=output_dir)
            results.append({
                "bagian": bagian,
                "narasi_id": item.get("narasi_id", ""),
                "image_prompt": prompt,
                **result,
            })
        except Exception as e:
            print(f"  ERROR generating image for {bagian}: {e}")
            results.append({
                "bagian": bagian,
                "narasi_id": item.get("narasi_id", ""),
                "image_prompt": prompt,
                "url": None,
                "local_path": None,
                "error": str(e),
            })

    return results
