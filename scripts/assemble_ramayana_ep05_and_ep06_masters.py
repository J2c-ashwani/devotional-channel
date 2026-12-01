#!/usr/bin/env python3
"""
Assemble and QA-extract 1080p Broadcast Masters for corrected Ramayana Ep 5 & Ep 6.
Produces:
  - storage/rendered/ramayana_ep05/Itihasa_Saga_Ramayana_Ep05_Hindi_MASTER.mp4
  - storage/rendered/ramayana_ep06/Itihasa_Saga_Ramayana_Ep06_Hindi_MASTER.mp4
And extracts per-scene QA audio (.mp3) and frames (.jpg) for verification before publishing.
"""

import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path("/Users/ashwanikumar/Downloads/devotional")
sys.path.insert(0, str(BASE_DIR))

from backend.app.agents.director_agent import ProductionDirectorAgent

SPECS = {
    "ramayana_ep05": {
        "episode_num": 5,
        "master_name": "Itihasa_Saga_Ramayana_Ep05_Hindi_MASTER.mp4",
        "scenes": [
            ("scene_01_ayodhya_departure", None, "पिता दशरथ के सत्य वचन हेतु प्रभु श्री राम, माता सीता और लक्ष्मण राजसी वस्त्र त्यागकर वन की ओर चल दिए!"),
            ("scene_02_citizens_plea_talking_head", "अयोध्यावासी नागरिक", "'हे राघव! आपके बिना अयोध्या सूनी है—कृपया हमें छोड़कर मत जाइए, हम भी वन में आपके साथ चलेंगे!'"),
            ("scene_03_rama_consoles_citizens", "प्रभु श्री राम", "'प्रिय प्रजाजनों! पिता के वचन का पालन ही मेरा धर्म है—आप सब अयोध्या लौटकर भरत का साथ दें!'"),
            ("scene_04_nishadaraj_guha_welcome", "निषादराज गुह", "'हे मित्र राम! यह संपूर्ण राज्य और मेरा सर्वस्व आपका है—कृपया मेरी कुटिया में ही विश्राम स्वीकार कीजिए!'"),
            ("scene_05_rama_hermit_vow", "प्रभु श्री राम", "'सखा गुह! आपका प्रेम अमूल्य है—पर चौदह वर्ष का वनवास तपस्वी नियम से ही पूर्ण करूँगा!'"),
            ("scene_06_outro_kevat_hook", "अगला भाग • केवट भक्ति", "प्रभु श्री राम गंगा तट पहुँचे—पर आगे किस भक्त ने चरण धोए बिना नाव पर बैठाने से मना किया? जानिए भाग 6 में!"),
        ],
    },
    "ramayana_ep06": {
        "episode_num": 6,
        "master_name": "Itihasa_Saga_Ramayana_Ep06_Hindi_MASTER.mp4",
        "scenes": [
            ("scene_01_ganga_ghat_arrival", None, "गंगा तट पर एक साधारण नाविक केवट ने स्वयं मर्यादा पुरुषोत्तम श्री राम को अपनी नाव में बैठाने से मना कर दिया!"),
            ("scene_02_kevat_playful_condition", "भक्त केवट", "'प्रभु! आपकी चरण-धूल से पत्थर स्त्री बन गया—यदि मेरी काठ की नाव उड़ गई, तो परिवार कैसे पालूँगा?'"),
            ("scene_03_rama_affectionate_consent", "प्रभु श्री राम", "'हे भक्त केवट! तुम्हारा प्रेम अद्भुत है—शीघ्र मेरे चरण धो लो और हमें गंगा पार करा दो!'"),
            ("scene_04_washing_lotus_feet", None, "भगवान श्री राम हँस पड़े और भक्त ने काठ की कठौती में प्रभु के पांव पखारकर चरणामृत सिर से लगाया!"),
            ("scene_05_kevat_refuses_gold", "भक्त केवट", "'हे प्रभु! एक ही जाति के हम दोनों पार उतारने वाले हैं—मुझे धन नहीं, बस आपकी भक्ति चाहिए!'"),
            ("scene_06_panchavati_surpanakha_hook", "अगला भाग • पंचवटी व शूर्पणखा", "गंगा पार कर श्री राम पंचवटी पधारे—पर आगे किस मायावी राक्षसी ने कुटिया पर संकट बुलाया? जानिए भाग 7 में!"),
        ],
    },
}


def run(cmd: list):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed:\n{' '.join(cmd)}\nSTDERR:\n{res.stderr}")
    return res


def probe_duration(path: Path) -> float:
    return float(
        run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)]).stdout.strip()
    )


def assemble_episode(ep_id: str):
    cfg = SPECS[ep_id]
    ep_dir = BASE_DIR / "storage" / "rendered" / ep_id
    work_dir = ep_dir / "work_master"
    qa_dir = ep_dir / "qa"
    work_dir.mkdir(parents=True, exist_ok=True)
    qa_dir.mkdir(parents=True, exist_ok=True)

    norm_clips, offsets = [], []
    cursor = 0.0
    print(f"\n🎬 Assembling {ep_id}...")
    for idx, (sid, speaker, text) in enumerate(cfg["scenes"], 1):
        src = ep_dir / f"{sid}.mp4"
        dur = probe_duration(src)
        fade_out = max(0.2, dur - 0.06)
        norm_p = work_dir / f"norm_{idx:02d}_{sid}.mp4"
        run([
            "ffmpeg", "-y", "-nostdin", "-i", str(src),
            "-filter_complex",
            f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p[v_out];"
            f"[0:a]loudnorm=I=-14:LRA=7:TP=-1.5,afade=t=in:st=0:d=0.05,afade=t=out:st={fade_out:.2f}:d=0.06[a_out]",
            "-map", "[v_out]", "-map", "[a_out]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
            str(norm_p),
        ])
        norm_clips.append(norm_p)
        offsets.append((cursor, cursor + dur, speaker, text))
        cursor += dur

    concat_txt = work_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in norm_clips) + "\n")
    concat_raw = work_dir / "concat_raw.mp4"
    run(["ffmpeg", "-y", "-nostdin", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(concat_raw)])

    badge_png = work_dir / "badge.png"
    ProductionDirectorAgent.create_header_badge("RAMAYANA", cfg["episode_num"], badge_png)

    input_args = ["-i", str(concat_raw), "-i", str(badge_png)]
    filter_parts = ["[0:v][1:v]overlay=0:0[v0]"]
    for i, (st, en, speaker, text) in enumerate(offsets):
        wrapped = ProductionDirectorAgent.wrap_hindi_lines(text, font_size=36, max_width=900)
        card_png = work_dir / f"sub_{i:02d}.png"
        ProductionDirectorAgent.create_subtitle_card(wrapped, card_png, speaker=speaker)
        input_args.extend(["-i", str(card_png)])
        in_idx = i + 2
        prev_lbl, next_lbl = f"v{i}", (f"v{i+1}" if i < len(offsets) - 1 else "v_final")
        sub_end = max(st + 0.5, en - (2.8 if "भाग" in (speaker or "") or i == len(offsets) - 1 else 0.3))
        filter_parts.append(f"[{prev_lbl}][{in_idx}:v]overlay=0:0:enable='between(t,{st+0.25:.2f},{sub_end:.2f})'[{next_lbl}]")

    master_path = ep_dir / cfg["master_name"]
    run([
        "ffmpeg", "-y", "-nostdin", *input_args,
        "-filter_complex", ";".join(filter_parts),
        "-map", "[v_final]", "-map", "0:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17",
        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
        str(master_path),
    ])

    final_dur = probe_duration(master_path)
    print(f"✅ READY: {master_path} ({final_dur:.2f}s | {master_path.stat().st_size / (1024*1024):.2f} MB)")

    # Extract QA audio + representative overlaid frames for inspection
    run(["ffmpeg", "-y", "-nostdin", "-i", str(master_path), "-vn", "-c:a", "libmp3lame", "-q:a", "3", str(qa_dir / f"{ep_id}_full_audio.mp3")])
    for ts in [4, 18, 30, 42, 56, 70]:
        if ts < final_dur - 1:
            run(["ffmpeg", "-y", "-nostdin", "-ss", str(ts), "-i", str(master_path), "-vframes", "1", "-q:v", "2", str(qa_dir / f"frame_{ts:02d}s.jpg")])


if __name__ == "__main__":
    for ep in (sys.argv[1:] or ["ramayana_ep05", "ramayana_ep06"]):
        assemble_episode(ep)
