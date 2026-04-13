from openai import OpenAI
from config import OPENAI_API_KEY, GPT_MODEL
import json

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_topics() -> list[dict]:
    """
    Prompt 1: Generate 10 unique, interesting topics suitable for clay animation.
    Returns list of dicts with 'title' and 'description'.
    """
    system_msg = (
        "Kamu adalah content creator ahli yang spesialis dalam konten edukasi viral "
        "bergaya Clay Animation untuk TikTok dan YouTube Shorts. "
        "Kamu selalu menghasilkan ide konten yang unik, menarik, dan jarang diketahui orang."
    )

    user_msg = (
        "BUATKAN 10 TOPIK KONTEN FAKTA MENARIK DAN UNIK DI DUNIA YANG JARANG ORANG TAHU, "
        "YANG COCOK UNTUK DIBAHAS DENGAN GAYA CLAY ANIMATION. \n\n"
        "Format output dalam JSON array dengan struktur:\n"
        "[{\"nomor\": 1, \"judul\": \"...\", \"deskripsi\": \"...\", \"kategori\": \"...\"}]\n\n"
        "Pastikan topik beragam: sains, sejarah, alam, budaya, teknologi, dll."
    )

    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.9,
        response_format={"type": "json_object"},
    )

    raw = response.choices[0].message.content
    data = json.loads(raw)

    # Handle berbagai bentuk output JSON
    if isinstance(data, list):
        return data
    for key in data:
        if isinstance(data[key], list):
            return data[key]
    return []
