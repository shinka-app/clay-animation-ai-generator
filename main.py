#!/usr/bin/env python3
"""
Clay Animation AI Video Generator - CLI Mode
Usage:
    python main.py                    # Interactive mode
    python main.py --topic "<topik>"  # Direct topic input
    python main.py --generate-topics  # Only generate topics
"""

import argparse
import json
import sys
from pathlib import Path
from config import OPENAI_API_KEY
from generator import (
    generate_topics,
    generate_script,
    generate_image_prompts,
    generate_all_images,
)
from exporter import export_full_project, export_markdown


def check_api_key():
    if not OPENAI_API_KEY:
        print("❌ ERROR: OPENAI_API_KEY belum diset!")
        print("   Salin .env.example → .env dan isi API key Anda.")
        sys.exit(1)


def run_generate_topics():
    print("\n🎨 Generating 10 topik Clay Animation...")
    topics = generate_topics()
    print("\n" + "=" * 60)
    print("📋 10 TOPIK CLAY ANIMATION TERPILIH")
    print("=" * 60)
    for t in topics:
        print(f"\n{t.get('nomor', '?')}. {t.get('judul', '')}")
        print(f"   Kategori: {t.get('kategori', '-')}")
        print(f"   {t.get('deskripsi', '')}")
    return topics


def run_full_pipeline(topic: str, topic_description: str = "", generate_images: bool = True):
    print(f"\n🚀 Memulai pipeline untuk topik: {topic}")

    # Step 1: Generate Script
    print("\n📝 [1/3] Generating skrip video...")
    script = generate_script(topic, topic_description)
    print(f"   ✅ Skrip berhasil dibuat: {len(script.get('segmen', []))} segmen")
    print(f"   💡 Tone: {script.get('tone_pencahayaan', '')}")
    print(f"   ⏱️  Durasi: {script.get('durasi_estimasi', '')}")

    # Step 2: Generate Image Prompts
    print("\n🖼️  [2/3] Generating image prompts clay animation...")
    image_prompts = generate_image_prompts(script)
    print(f"   ✅ {len(image_prompts)} image prompts berhasil dibuat")

    # Step 3: Generate Images (optional, costs credits)
    image_results = []
    if generate_images:
        print("\n🎨 [3/3] Generating images dengan DALL-E...")
        slug = topic.lower().replace(" ", "_")[:20]
        image_results = generate_all_images(image_prompts, topic_slug=slug)
        success = sum(1 for r in image_results if r.get("local_path"))
        print(f"   ✅ {success}/{len(image_results)} gambar berhasil digenerate")
    else:
        print("\n⏭️  [3/3] Skip image generation (--no-images flag)")

    # Export
    print("\n💾 Exporting hasil...")
    json_path = export_full_project(topic, script, image_prompts, image_results)
    md_path = export_markdown(topic, script, image_prompts, image_results)
    print(f"   📄 JSON: {json_path}")
    print(f"   📝 Markdown: {md_path}")

    print("\n" + "=" * 60)
    print("🎉 PIPELINE SELESAI!")
    print("=" * 60)
    return script, image_prompts, image_results


def interactive_mode():
    print("\n" + "=" * 60)
    print("🎬 CLAY ANIMATION AI VIDEO GENERATOR")
    print("=" * 60)

    print("\nPilih mode:")
    print("  1. Generate 10 topik dulu, lalu pilih")
    print("  2. Input topik manual")
    choice = input("\nPilihan (1/2): ").strip()

    topic = ""
    topic_description = ""

    if choice == "1":
        topics = run_generate_topics()
        print("\nMasukkan nomor topik yang ingin dibuat skripnya (1-10):")
        try:
            num = int(input("Nomor: ").strip()) - 1
            selected = topics[num]
            topic = selected.get("judul", "")
            topic_description = selected.get("deskripsi", "")
        except (ValueError, IndexError):
            print("Input tidak valid. Keluar.")
            sys.exit(1)
    else:
        topic = input("Masukkan topik video: ").strip()
        topic_description = input("Deskripsi singkat (opsional): ").strip()

    gen_img = input("\nGenerate gambar dengan DALL-E? (y/n, default: y): ").strip().lower()
    generate_images = gen_img != "n"

    run_full_pipeline(topic, topic_description, generate_images)


def main():
    check_api_key()

    parser = argparse.ArgumentParser(description="Clay Animation AI Video Generator")
    parser.add_argument("--topic", type=str, help="Topik video langsung")
    parser.add_argument("--topic-desc", type=str, default="", help="Deskripsi topik")
    parser.add_argument("--generate-topics", action="store_true", help="Hanya generate topik")
    parser.add_argument("--no-images", action="store_true", help="Skip image generation")
    args = parser.parse_args()

    if args.generate_topics:
        run_generate_topics()
    elif args.topic:
        run_full_pipeline(args.topic, args.topic_desc, not args.no_images)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
