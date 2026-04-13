from openai import OpenAI
from config import OPENAI_API_KEY, GPT_MODEL, MASTER_PROMPT_CLAY
import json

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_image_prompts(script_data: dict) -> list[dict]:
    """
    Prompt 3: Generate clay animation image prompts for each script segment.
    Each prompt starts with MASTER_PROMPT_CLAY and is max 800 characters.
    Returns list of dicts with 'bagian', 'narasi', 'image_prompt'.
    """
    system_msg = (
        "Kamu adalah prompt engineer ahli untuk text-to-image AI, "
        "spesialis dalam gaya Clay Animation / Claymation 3D. "
        "Kamu membuat prompt visual yang sangat detail, sinematik, dan kaya elemen. "
        f"Setiap prompt HARUS dimulai dengan master prompt berikut: {MASTER_PROMPT_CLAY}"
    )

    segmen_list = []
    for seg in script_data.get("segmen", []):
        segmen_list.append(
            {
                "bagian": seg.get("bagian", ""),
                "narasi": seg.get("narasi", ""),
                "arahan_visual": seg.get("arahan_visual", ""),
            }
        )

    user_msg = (
        f"Topik video: {script_data.get('topik', '')}\n"
        f"Tone pencahayaan: {script_data.get('tone_pencahayaan', '')}\n\n"
        f"Buatkan IMAGE PROMPT bergaya CLAY ANIMATION untuk setiap segmen berikut:\n"
        f"{json.dumps(segmen_list, ensure_ascii=False, indent=2)}\n\n"
        f"ATURAN PENTING:\n"
        f"1. Setiap prompt HARUS dimulai dengan: {MASTER_PROMPT_CLAY}\n"
        f"2. Maksimal 800 karakter per prompt\n"
        f"3. Super detail, banyak elemen pendukung clay\n"
        f"4. Sesuaikan dengan arahan visual dan narasi\n"
        f"5. Gunakan bahasa Inggris untuk prompt gambar\n\n"
        f"Format output JSON:\n"
        f"{{\"prompts\": ["
        f"{{\"bagian\": \"...\", \"narasi_id\": \"...\", \"image_prompt\": \"...\"}}]}}"
    )

    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.8,
        response_format={"type": "json_object"},
    )

    data = json.loads(response.choices[0].message.content)
    return data.get("prompts", [])
