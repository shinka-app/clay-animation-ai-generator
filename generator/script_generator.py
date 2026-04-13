from openai import OpenAI
from config import OPENAI_API_KEY, GPT_MODEL, SCRIPT_STRUCTURE
import json

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_script(topic: str, topic_description: str = "") -> dict:
    """
    Prompt 2: Generate full TikTok/Short video script with clay animation style.
    Returns structured script with narration, visual direction, and lighting tone.
    """
    system_msg = (
        "Kamu adalah scriptwriter profesional untuk konten TikTok dan YouTube Shorts "
        "bergaya Clay Animation edukatif. "
        "Kamu menulis narasi yang informatif, mengedukasi, dan engaging. "
        "Setiap kalimat disertai arahan visual yang super detail dan kaya elemen."
    )

    structure_str = "\n".join([f"{i+1}. {s}" for i, s in enumerate(SCRIPT_STRUCTURE)])

    user_msg = (
        f"BUATKAN SKRIP KONTEN VIDEO TIKTOK/SHORT BERGAYA STORYTELLING EDUKASI, "
        f"UNTUK KONTEN DENGAN GAYA CLAY ANIMATION.\n"
        f"TOPIKNYA: {topic}\n"
        f"DESKRIPSI TOPIK: {topic_description}\n\n"
        f"GUNAKAN BAHASA INFORMATIF DAN MENGEDUKASI PADA NARASINYA. "
        f"LALU BUATKAN VISUALISASINYA DENGAN MENARIK, SUPER DETAIL, DAN BANYAK ELEMEN PENDUKUNG.\n\n"
        f"ADAPUN STRUKTUR SKRIPNYA SEBAGAI BERIKUT:\n{structure_str}\n\n"
        f"TAMBAHKAN TONE PENCAHAYAAN YANG COCOK DENGAN TOPIK. "
        f"SERTAKAN JUGA ARAHAN VISUALISASINYA UNTUK SETIAP KALIMAT.\n\n"
        f"Format output dalam JSON dengan struktur:\n"
        f"{{\n"
        f"  \"topik\": \"...\",\n"
        f"  \"tone_pencahayaan\": \"...\",\n"
        f"  \"durasi_estimasi\": \"...\",\n"
        f"  \"segmen\": [\n"
        f"    {{\n"
        f"      \"bagian\": \"HOOK\",\n"
        f"      \"narasi\": \"...\",\n"
        f"      \"arahan_visual\": \"...\",\n"
        f"      \"durasi_detik\": 5\n"
        f"    }}\n"
        f"  ]\n"
        f"}}"
    )

    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ],
        temperature=0.85,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)
