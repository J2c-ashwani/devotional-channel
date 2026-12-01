#!/usr/bin/env python3
"""
Pure Google Vertex Text-to-Video (gemini-omni-1.2-flash, 1080x1920) generator
for corrected Ramayana Episode 5 (Van Gaman & Nishadaraj) and Episode 6 (Kevat Bhakti).
"""

import base64
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from google import genai
from google.cloud import storage
from google.genai._gaos.types import interactions

BASE_DIR = Path("/Users/ashwanikumar/Downloads/devotional")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = str(BASE_DIR / "service-account.json")
os.environ["GOOGLE_CLOUD_PROJECT"] = "devotional-youtube-514907"
GCS_BUCKET = "itihasa-saga-storage-514907"

RAMA_CROWN = (
    "authentic ancient Surya-vamsha royal golden crown (Kirita Mukuta) adorned with rubies and pearls, "
    "STRICTLY NO peacock feather, NO mayur pankh, classical saffron hermit/prince drapes, serene luminous lotus eyes"
)

EPISODES = {
    "ramayana_ep05": [
        {
            "id": "scene_01_ayodhya_departure",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k live-action Indian Ramayana epic film scene at misty golden dawn outside Ayodhya palace gates. No on-screen text.\n"
                f"[0-12s] Majestic Prince Shri Rama ({RAMA_CROWN}) in saffron forest robes walks serenely beside Mata Sita (crimson-gold silk saree) and youthful Lakshmana past weeping citizens of Ayodhya.\n"
                "Voiceover [0.5s-9.8s] — Deep warm resonant mature Indian male Kathavachak narrator speaking clearly every Hindi word over gentle sad bansuri and footsteps, leaving 2s music tail: "
                "'पिता दशरथ के सत्य वचन हेतु प्रभु श्री राम, माता सीता और लक्ष्मण राजसी वस्त्र त्यागकर वन की ओर चल दिए!'"
            ),
        },
        {
            "id": "scene_02_citizens_plea_talking_head",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological talking-head scene on the golden banks of sacred river Saryu at sunrise. No on-screen text.\n"
                "[0-12s] Tearful weathered elderly Ayodhya citizen in simple cotton dhoti-angavastram folding trembling hands in medium close-up talking-head, speaking directly to Shri Rama in clear emotional Hindi with exact realistic lip-sync, finishing by 10s leaving 2s river ambience: "
                "'हे राघव! आपके बिना अयोध्या सूनी है—कृपया हमें छोड़कर मत जाइए, हम भी वन में आपके साथ चलेंगे!'"
            ),
        },
        {
            "id": "scene_03_rama_consoles_citizens",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian epic talking-head scene on the sunlit Saryu riverbank. No on-screen text.\n"
                f"[0-12s] Heroic medium close-up talking-head of noble serene Prince Shri Rama ({RAMA_CROWN}) looking lovingly with gentle calm smile at the townspeople, speaking clearly in a deep, warm, soothing royal Hindi voice with crisp lip-sync, finishing smoothly by 10s: "
                "'प्रिय प्रजाजनों! पिता के वचन का पालन ही मेरा धर्म है—आप सब अयोध्या लौटकर भरत का साथ दें!'"
            ),
        },
        {
            "id": "scene_04_nishadaraj_guha_welcome",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological talking-head scene beneath an ancient spreading banyan grove at Shringaverpur near Ganga at twilight. No on-screen text.\n"
                "[0-12s] Medium close-up talking-head of dignified loyal chieftain Nishadaraj Guha (silver-streaked beard, maroon cotton shawl, rudraksha mala) folding hands joyfully before Shri Rama, speaking clearly in heartfelt respectful Hindi with realistic lip-sync, finishing before 10s: "
                "'हे मित्र राम! यह संपूर्ण राज्य और मेरा सर्वस्व आपका है—कृपया मेरी कुटिया में ही विश्राम स्वीकार कीजिए!'"
            ),
        },
        {
            "id": "scene_05_rama_hermit_vow",
            "duration": "15s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian epic evening firelight scene on the Ganga bank at Shringaverpur. No on-screen text.\n"
                f"[0-9.5s] Close-up talking-head of noble radiant Shri Rama ({RAMA_CROWN}) embracing Guha's devotion and speaking gently with firm serene dignity and exact Hindi lip-sync, finishing clearly by 9.2s: "
                "'सखा गुह! आपका प्रेम अमूल्य है—पर चौदह वर्ष का वनवास तपस्वी नियम से ही पूर्ण करूँगा!'\n"
                "[9.5-15s] Peaceful twilight transition beside a warm glowing campfire where loyal Lakshmana stands vigilant guard beside Nishadaraj Guha overlooking sacred river waters with serene bansuri music (no speech after 9.5s)."
            ),
        },
        {
            "id": "scene_06_outro_kevat_hook",
            "duration": "14s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological finale on the wide shimmering golden banks of holy river Ganga at sunrise. No on-screen text.\n"
                f"[0-8s] Shri Rama ({RAMA_CROWN}), Mata Sita in crimson-gold silk, and Lakshmana walking down stone steps toward the sacred Ganga.\n"
                "[8-14s] Cut to a humble devout boatman Kevat standing firmly beside his wooden ferry boat smiling thoughtfully as distant temple bells and resounding Shankh conch echo.\n"
                "Voiceover [0.5s-11.2s] — Commanding resonant Indian male Kathavachak narrator speaking clearly every Hindi word before the booming Shankh conch from 11.2s-14s: "
                "'प्रभु श्री राम गंगा तट पहुँचे—पर आगे किस भक्त ने चरण धोए बिना नाव पर बैठाने से मना किया? जानिए भाग 6 में!'"
            ),
        },
    ],
    "ramayana_ep06": [
        {
            "id": "scene_01_ganga_ghat_arrival",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k live-action Indian Ramayana epic film scene along the misty golden ghats of sacred river Ganga at sunrise. No on-screen text.\n"
                f"[0-12s] Radiantly serene Shri Rama ({RAMA_CROWN}), graceful Mata Sita in crimson-gold saree, and Lakshmana approach a rustic wooden ferry anchored by humble boatman Kevat.\n"
                "Voiceover [0.5s-10.0s] — Deep warm mature Indian male Kathavachak narrator speaking crisply over gentle Ganga ripples and flute music, leaving 2s music tail: "
                "'गंगा तट पर एक साधारण नाविक केवट ने स्वयं मर्यादा पुरुषोत्तम श्री राम को अपनी नाव में बैठाने से मना कर दिया!'"
            ),
        },
        {
            "id": "scene_02_kevat_playful_condition",
            "duration": "15s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological talking-head scene beside a wooden boat on holy river Ganga. No on-screen text.\n"
                "[0-11s] Expressive close-up talking-head of humble bearded boatman Kevat (simple brown cotton dhoti, tilak, tearful loving eyes) bowing with folded hands and speaking earnestly yet playfully in Hindi with exact lip-sync, finishing completely before 10.5s: "
                "'प्रभु! आपकी चरण-धूल से पत्थर स्त्री बन गया—यदि मेरी काठ की नाव उड़ गई, तो परिवार कैसे पालूँगा?'\n"
                "[10.8-15s] Silent smiling reaction of Shri Rama over calm flowing river water and gentle bansuri flute music ONLY—strictly zero speech, zero voice, zero vocal murmurs after 10.5s."
            ),
        },
        {
            "id": "scene_03_rama_affectionate_consent",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological hero talking-head scene on sunlit Ganga bank. No on-screen text.\n"
                f"[0-12s] Radiant warm medium close-up talking-head of smiling Bhagwan Shri Rama ({RAMA_CROWN}) looking lovingly at Kevat and speaking in a gentle melodic compassionate Hindi baritone with crisp realistic lip-sync, finishing cleanly by 10s: "
                "'हे भक्त केवट! तुम्हारा प्रेम अद्भुत है—शीघ्र मेरे चरण धो लो और हमें गंगा पार करा दो!'"
            ),
        },
        {
            "id": "scene_04_washing_lotus_feet",
            "duration": "15s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k intensely devotional Indian epic scene on the sacred stone ghat of Ganga. No on-screen text.\n"
                "[0-15s] Joyful boatman Kevat kneeling tearfully and gently pouring sparkling sacred Ganga water from a brass vessel into a carved wooden basin over the feet of seated Shri Rama — Shri Rama has natural warm wheatish golden-tan human skin tone (strictly NOT blue or grey skin), simple saffron-silk vanavasi attire, and a smooth rounded pure gold Surya-vamsha Kirita Mukuta dome inlaid ONLY with small rubies and pearls (strictly ZERO peacock feather, ZERO mayur pankh, ZERO bird plume, ZERO Krishna iconography) — as Mata Sita and Lakshmana watch smiling beneath golden sunlight and soft showering marigold petals.\n"
                "Voiceover [0.5s-11.0s] — Deep warm resonant Kathavachak narrator speaking clearly over joyful temple bells and bansuri, leaving 4s pure devotional music: "
                "'भगवान श्री राम हँस पड़े और भक्त ने काठ की कठौती में प्रभु के पांव पखारकर चरणामृत सिर से लगाया!'"
            ),
        },
        {
            "id": "scene_05_kevat_refuses_gold",
            "duration": "12s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian devotional talking-head scene on the opposite green bank of Ganga at golden hour. No on-screen text.\n"
                "[0-12s] Close-up talking-head of humble glowing boatman Kevat bowing deeply with folded hands, declining the gold ring offered by Mata Sita and speaking tearfully to Shri Rama in clear Hindi with exact lip-sync, finishing by 10s: "
                "'हे प्रभु! एक ही जाति के हम दोनों पार उतारने वाले हैं—मुझे धन नहीं, बस आपकी भक्ति चाहिए!'"
            ),
        },
        {
            "id": "scene_06_panchavati_surpanakha_hook",
            "duration": "14s",
            "prompt": (
                "Cinematic 9:16 vertical photorealistic 8k Indian mythological finale transitioning from tranquil Ganga into deep ancient Panchavati forest at dusk. No on-screen text.\n"
                f"[0-8s] Shri Rama ({RAMA_CROWN}), Mata Sita, and Lakshmana walking peacefully down an emerald forest path beside river Godavari.\n"
                "[8-14s] Dramatic glimpse of eerie crimson-black forest shadows and an ominous silhouette approaching the bamboo hermitage while distant thunder and sacred Shankh conch echo loudly.\n"
                "Voiceover [0.5s-11.0s] — Commanding resonant Kathavachak narrator speaking crisply before the booming Shankh finish from 11s-14s: "
                "'गंगा पार कर श्री राम पंचवटी पधारे—पर आगे किस मायावी राक्षसी ने कुटिया पर संकट बुलाया? जानिए भाग 7 में!'"
            ),
        },
    ],
}


def generate_scene(ep_id: str, scene_cfg: dict, idx: int, total: int):
    out_dir = BASE_DIR / "storage" / "rendered" / ep_id
    out_dir.mkdir(parents=True, exist_ok=True)
    sid = scene_cfg["id"]
    out_file = out_dir / f"{sid}.mp4"
    if out_file.exists() and out_file.stat().st_size > 200_000:
        print(f"[{ep_id} {idx}/{total}] Skipping {sid} (already cached: {out_file.stat().st_size:,} bytes)")
        return out_file

    client = genai.Client(
        vertexai=True,
        project="devotional-youtube-514907",
        location="global",
        http_options={"timeout": 600000},
    )
    gcs_target = f"gs://{GCS_BUCKET}/{ep_id}_t2v/{sid}_{int(time.time())}.mp4"
    fmt = interactions.VideoResponseFormat(
        type="video",
        aspect_ratio="9:16",
        duration=scene_cfg["duration"],
        resolution="1080p",
        delivery="uri",
        gcs_uri=gcs_target,
    )

    print(f"[{ep_id} {idx}/{total}] 🎬 Generating 1080p Vertex Text-to-Video ({scene_cfg['duration']}): {sid}...")
    for attempt in range(2):
        try:
            interaction = client.interactions.create(
                model="gemini-omni-1.2-flash",
                input=scene_cfg["prompt"],
                response_format=fmt,
            )
            ov = getattr(interaction, "output_video", None)
            uri = getattr(ov, "uri", None) if ov else None
            if not uri:
                for step in getattr(interaction, "steps", []) or []:
                    for c in getattr(step, "content", []) or []:
                        if getattr(c, "type", None) == "video" and getattr(c, "uri", None):
                            uri = c.uri
                            break
            if uri and uri.startswith("gs://"):
                parts = uri.replace("gs://", "").split("/", 1)
                sc = storage.Client(project="devotional-youtube-514907")
                sc.bucket(parts[0]).blob(parts[1]).download_to_filename(str(out_file))
                print(f"✅ [{ep_id} {idx}/{total}] {sid}: {out_file.stat().st_size:,} bytes (GCS)")
                return out_file
            elif ov and getattr(ov, "data", None):
                raw_bytes = base64.b64decode(ov.data) if isinstance(ov.data, str) else ov.data
                out_file.write_bytes(raw_bytes)
                print(f"✅ [{ep_id} {idx}/{total}] {sid}: {len(raw_bytes):,} bytes (inline)")
                return out_file
            raise RuntimeError(f"Empty payload: status={getattr(interaction, 'status', None)}")
        except Exception as e:
            print(f"⚠️ [{ep_id} {idx}/{total}] Attempt {attempt+1} failed for {sid}: {e}")
            if attempt == 0:
                time.sleep(3)
                fmt = interactions.VideoResponseFormat(
                    type="video",
                    aspect_ratio="9:16",
                    duration=scene_cfg["duration"],
                    resolution="720p",
                    delivery="inline",
                )
    raise RuntimeError(f"Failed generating {ep_id}/{sid}")


def main():
    targets = sys.argv[1:] or ["ramayana_ep05", "ramayana_ep06"]
    tasks = []
    for ep_id in targets:
        scenes = EPISODES[ep_id]
        for i, sc in enumerate(scenes, 1):
            tasks.append((ep_id, sc, i, len(scenes)))

    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(generate_scene, ep_id, sc, i, tot): (ep_id, sc["id"]) for ep_id, sc, i, tot in tasks}
        for fut in as_completed(futs):
            fut.result()

    for ep_id in targets:
        print(f"\n=== {ep_id.upper()} PROBE ===")
        out_dir = BASE_DIR / "storage" / "rendered" / ep_id
        for sc in EPISODES[ep_id]:
            p = out_dir / f"{sc['id']}.mp4"
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "stream=width,height,codec_type:format=duration", "-of", "compact", str(p)],
                capture_output=True, text=True,
            )
            print(f"{sc['id']}: {probe.stdout.strip().replace(chr(10), ' | ')}")


if __name__ == "__main__":
    main()
