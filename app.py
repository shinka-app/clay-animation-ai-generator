import streamlit as st
import json
from pathlib import Path
from config import OPENAI_API_KEY, MASTER_PROMPT_CLAY
from generator import (
    generate_topics,
    generate_script,
    generate_image_prompts,
    generate_image,
)
from exporter import export_full_project, export_markdown

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Clay Animation AI Generator",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
.clay-header { background: linear-gradient(135deg, #FF6B6B, #FFD93D, #6BCB77, #4D96FF);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    font-size: 2.5rem; font-weight: 900; }
.segment-card { background: #1e1e2e; border-radius: 16px; padding: 1.5rem;
    border-left: 4px solid #FFD93D; margin-bottom: 1rem; }
.prompt-box { background: #2a2a3e; border-radius: 12px; padding: 1rem;
    font-family: monospace; font-size: 0.8rem; color: #a0a0c0; }
.stButton>button { border-radius: 12px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Konfigurasi")
    api_key_input = st.text_input("OpenAI API Key", value=OPENAI_API_KEY, type="password")
    generate_imgs = st.toggle("🎨 Generate Images (DALL-E)", value=False)
    st.markdown("---")
    st.markdown("### 📖 Cara Pakai")
    st.markdown("""
1. Masukkan API Key
2. Klik **Generate Topik** untuk ide
3. Pilih topik atau ketik manual
4. Klik **Generate Skrip**
5. Klik **Generate Image Prompts**
6. *(Opsional)* Generate Gambar
""")
    st.markdown("---")
    st.markdown("### 🎨 Master Prompt Clay")
    st.code(MASTER_PROMPT_CLAY, language=None)

# ── Main UI ───────────────────────────────────────────────────
st.markdown('<div class="clay-header">🎬 Clay Animation AI Generator</div>', unsafe_allow_html=True)
st.markdown("**AI-powered TikTok/Shorts script generator bergaya Claymation**")
st.markdown("---")

# Override API key
if api_key_input:
    import openai
    openai.api_key = api_key_input
    from config import OPENAI_API_KEY

# ── Tab Layout ────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📋 Topik", "📝 Skrip", "🖼️ Gambar"])

# ── TAB 1: Topik ──────────────────────────────────────────────
with tab1:
    st.subheader("Prompt 1: Generate Topik Clay Animation")
    if st.button("🎲 Generate 10 Topik", type="primary", use_container_width=True):
        with st.spinner("Generating topik unik & menarik..."):
            try:
                topics = generate_topics()
                st.session_state["topics"] = topics
            except Exception as e:
                st.error(f"Error: {e}")

    if "topics" in st.session_state:
        st.success(f"✅ {len(st.session_state['topics'])} topik berhasil digenerate!")
        for t in st.session_state["topics"]:
            with st.expander(f"**{t.get('nomor', '?')}. {t.get('judul', '')}** — _{t.get('kategori', '')}_"):
                st.write(t.get("deskripsi", ""))
                if st.button(f"Pakai topik ini", key=f"pick_{t.get('nomor')}"):
                    st.session_state["selected_topic"] = t.get("judul", "")
                    st.session_state["selected_topic_desc"] = t.get("deskripsi", "")
                    st.success(f"✅ Topik dipilih: {t.get('judul')}")

# ── TAB 2: Skrip ──────────────────────────────────────────────
with tab2:
    st.subheader("Prompt 2: Generate Skrip Video")

    col1, col2 = st.columns([2, 1])
    with col1:
        default_topic = st.session_state.get("selected_topic", "")
        topic_input = st.text_input("Topik Video", value=default_topic, placeholder="Contoh: Fenomena Api Abadi Majapahit")
    with col2:
        desc_input = st.text_area("Deskripsi (opsional)", value=st.session_state.get("selected_topic_desc", ""), height=100)

    if st.button("📝 Generate Skrip", type="primary", use_container_width=True, disabled=not topic_input):
        with st.spinner("Menulis skrip storytelling edukasi..."):
            try:
                script = generate_script(topic_input, desc_input)
                st.session_state["script"] = script
                st.session_state["current_topic"] = topic_input
            except Exception as e:
                st.error(f"Error: {e}")

    if "script" in st.session_state:
        script = st.session_state["script"]
        st.success(f"✅ Skrip selesai: {len(script.get('segmen', []))} segmen")

        col_a, col_b = st.columns(2)
        col_a.metric("Tone Pencahayaan", script.get("tone_pencahayaan", "-"))
        col_b.metric("Estimasi Durasi", script.get("durasi_estimasi", "-"))

        st.markdown("### 📄 Skrip Lengkap")
        for seg in script.get("segmen", []):
            with st.container():
                st.markdown(f'<div class="segment-card">', unsafe_allow_html=True)
                st.markdown(f"#### 🎬 {seg.get('bagian', '')} _(~{seg.get('durasi_detik', '?')}s)_")
                st.markdown(f"**🎙️ Narasi:** {seg.get('narasi', '')}")
                st.markdown(f"**🎨 Arahan Visual:** {seg.get('arahan_visual', '')}")
                st.markdown('</div>', unsafe_allow_html=True)

        st.download_button(
            "📥 Download Skrip (JSON)",
            data=json.dumps(script, ensure_ascii=False, indent=2),
            file_name=f"script_{topic_input[:20]}.json",
            mime="application/json",
        )

# ── TAB 3: Gambar ─────────────────────────────────────────────
with tab3:
    st.subheader("Prompt 3: Generate Image Prompts & Gambar")

    if "script" not in st.session_state:
        st.info("💡 Generate skrip dulu di tab Skrip")
    else:
        if st.button("🖼️ Generate Image Prompts", type="primary", use_container_width=True):
            with st.spinner("Membuat prompt gambar clay animation..."):
                try:
                    prompts = generate_image_prompts(st.session_state["script"])
                    st.session_state["image_prompts"] = prompts
                except Exception as e:
                    st.error(f"Error: {e}")

        if "image_prompts" in st.session_state:
            prompts = st.session_state["image_prompts"]
            st.success(f"✅ {len(prompts)} image prompts siap!")

            all_images = []
            for i, p in enumerate(prompts):
                with st.expander(f"**{p.get('bagian', '')}**"):
                    st.markdown('<div class="prompt-box">' + p.get("image_prompt", "") + '</div>', unsafe_allow_html=True)
                    st.caption(f"Karakter: {len(p.get('image_prompt', ''))}")

                    if generate_imgs:
                        if st.button(f"🎨 Generate Gambar", key=f"gen_img_{i}"):
                            with st.spinner("Generating dengan DALL-E 3..."):
                                try:
                                    result = generate_image(
                                        p.get("image_prompt", ""),
                                        filename=f"{i+1:02d}_{p.get('bagian','')[:20]}.png",
                                    )
                                    st.image(result["local_path"], caption=p.get("bagian", ""), use_column_width=True)
                                    all_images.append(result)
                                except Exception as e:
                                    st.error(f"Error: {e}")

            # Download all prompts
            st.download_button(
                "📥 Download Semua Image Prompts (JSON)",
                data=json.dumps(prompts, ensure_ascii=False, indent=2),
                file_name=f"image_prompts_{st.session_state.get('current_topic', 'video')[:20]}.json",
                mime="application/json",
            )
