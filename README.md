# 🎬 Clay Animation AI Video Generator

> AI-powered generator untuk membuat skrip video TikTok/Shorts bergaya **Clay Animation** dengan 3 prompt pipeline otomatis.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=flat-square&logo=streamlit)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-green?style=flat-square&logo=openai)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 🌟 Fitur Utama

| Prompt | Fungsi | Model |
|--------|--------|-------|
| **Prompt 1** | Generate 10 topik fakta unik untuk clay animation | GPT-4o |
| **Prompt 2** | Buat skrip lengkap TikTok/Short (7 segmen + arahan visual) | GPT-4o |
| **Prompt 3** | Generate image prompt claymation (800 karakter/visual) | GPT-4o + DALL-E 3 |

### Struktur Skrip Otomatis
1. 🪝 **HOOK** — Pembuka yang menarik perhatian
2. 📢 **PERKENALAN TOPIK**
3. 📚 **PENJELASAN 1** — Asal-usul / Fakta Dasar
4. 💥 **PENJELASAN 2** — Wow Factor
5. 🔍 **FAKTA UNIK** — Sisi Lain yang mengejutkan
6. 🎓 **EDUKASI** — Pelajaran penting
7. 📣 **CALL TO ACTION**

---

## 🚀 Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/shinka-app/clay-animation-ai-generator.git
cd clay-animation-ai-generator
pip install -r requirements.txt
```

### 2. Setup API Key
```bash
cp .env.example .env
# Edit .env dan masukkan OPENAI_API_KEY kamu
```

### 3. Jalankan Web UI (Streamlit)
```bash
streamlit run app.py
```

### 4. Atau CLI Mode
```bash
# Interactive mode
python main.py

# Generate topik saja
python main.py --generate-topics

# Direct topic (tanpa generate gambar)
python main.py --topic "Misteri Api Abadi" --no-images

# Full pipeline dengan gambar
python main.py --topic "Fenomena Danau Pink" --topic-desc "Danau berwarna pink di Australia"
```

---

## 📁 Struktur Project

```
clay-animation-ai-generator/
├── app.py                    # 🌐 Streamlit Web UI
├── main.py                   # 💻 CLI Interface
├── config.py                 # ⚙️ Konfigurasi & Master Prompt
├── requirements.txt
├── .env.example
│
├── generator/
│   ├── topic_generator.py    # Prompt 1: Generate topik
│   ├── script_generator.py   # Prompt 2: Generate skrip
│   ├── image_prompt_generator.py  # Prompt 3: Generate image prompts
│   └── image_generator.py    # DALL-E image generation
│
├── exporter/
│   ├── json_exporter.py      # Export ke JSON
│   └── markdown_exporter.py  # Export ke Markdown
│
└── output/                   # Hasil output (auto-created)
    ├── images/               # Gambar hasil DALL-E
    ├── project_*.json        # Export proyek lengkap
    └── script_*.md           # Export skrip Markdown
```

---

## 🎨 Master Prompt Clay Animation

Setiap image prompt menggunakan master prompt ini:
```
CINEMATIC 3D CLAYMATION, ULTRA-DETAILED HANDCRAFTED WORLD.
COLORFUL PLASTICINE TEXTURES, VISIBLE FINGERPRINTS,
VIBRANT LAYERED ENVIRONMENT, DYNAMIC LIGHTING, SOFT SHADOWS,
FILM GRAIN FEEL, SMOOTH STOP MOTION BLUR, RICH STORYBOOK VIBE.
```

---

## 🛠️ Konfigurasi .env

```env
OPENAI_API_KEY=sk-...
GPT_MODEL=gpt-4o
IMAGE_MODEL=dall-e-3
IMAGE_SIZE=1024x1792    # Portrait untuk TikTok/Shorts
IMAGE_QUALITY=hd
```

---

## 💡 Contoh Output

**Topik yang dihasilkan Prompt 1:**
> "Kota Bawah Tanah yang Ditinggalkan di Turki — Derinkuyu"

**Segmen HOOK (Prompt 2):**
> *Narasi:* "Bayangkan sebuah kota lengkap tersembunyi 60 meter di bawah tanah, mampu menampung 20.000 orang — dan tidak ada yang menyadarinya selama berabad-abad!"
> *Arahan Visual:* "Kamera zoom-in dramatis menuju retakan di lantai tanah, lalu menembus ke dalam dunia bawah tanah yang bercahaya, penuh ornamen clay dan tekstur batu plastisin..."

**Image Prompt (Prompt 3):**
> "CINEMATIC 3D CLAYMATION, ULTRA-DETAILED HANDCRAFTED WORLD... [800 karakter detail claymation]"

---

## 📄 License

MIT License © 2026 [shinka-app](https://github.com/shinka-app)
