#!/usr/bin/env python3
"""
Single-Shot Live Multi-Platform Publisher for Corrected Ramayana Ep 5 & Ep 6.
Usage:
  python scripts/publish_ramayana_ep05_and_ep06.py ramayana_ep05
  python scripts/publish_ramayana_ep05_and_ep06.py ramayana_ep06
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path("/Users/ashwanikumar/Downloads/devotional")
sys.path.insert(0, str(BASE_DIR))

from scripts.upload_to_youtube import upload_to_youtube
from backend.app.modules.meta.uploader import MetaReelUploader
from backend.app.modules.mythology.episodic_ledger import EpisodicLedger
from backend.app.modules.scriptwriting.originality_guard import OriginalityGuard
from backend.app.agents.social_media_manager_agent import SocialMediaManagerAgent

META_CATALOG = {
    "ramayana_ep05": {
        "video": BASE_DIR / "storage" / "rendered" / "ramayana_ep05" / "Itihasa_Saga_Ramayana_Ep05_Hindi_MASTER.mp4",
        "title": "श्री राम का वन गमन और निषादराज मिलन! 🙏🏹 | रामायण भाग 5 #shorts",
        "ledger_title": "श्री राम का वन गमन: सरयू तट पर अयोध्यावासियों का विलाप और निषादराज मिलन",
        "hook": "पिता दशरथ के सत्य वचन हेतु प्रभु श्री राम, माता सीता और लक्ष्मण राजसी वस्त्र त्यागकर वन की ओर चल दिए!",
        "description": (
            "पिता दशरथ के सत्य वचन का पालन करने हेतु मर्यादा पुरुषोत्तम श्री राम, माता सीता और लक्ष्मण अयोध्या त्यागकर वन की ओर चल दिए। "
            "सरयू तट पर रोते अयोध्यावासियों को सांत्वना देकर जब प्रभु श्रृंगवेरपुर पहुँचे, तो सखा निषादराज गुह ने अपना संपूर्ण राज्य उनके चरणों में अर्पित कर दिया!\n\n"
            "पर आगे गंगा तट पर किस भक्त ने चरण धोए बिना प्रभु को नाव में बैठाने से मना किया? जानिए भाग 6 में!\n\n"
            "🔔 भाग 6 देखने के लिए @itihasasaga को अभी सब्सक्राइब और फॉलो करें!\n\n"
            "📜 प्रामाणिक स्रोत: वाल्मीकि रामायण (अयोध्याकाण्ड सर्ग 45-52)\n\n"
            "#ramayana #shreeram #vangaman #nishadaraj #ayodhya #matasita #itihasasaga #sanatandharma #shorts #reels"
        ),
        "tags": ["रामायण", "श्री राम वन गमन", "निषादराज गुह", "सरयू", "अयोध्या", "ramayana", "itihasa saga", "shorts"],
    },
    "ramayana_ep06": {
        "video": BASE_DIR / "storage" / "rendered" / "ramayana_ep06" / "Itihasa_Saga_Ramayana_Ep06_Hindi_MASTER.mp4",
        "title": "केवट की अनूठी भक्ति: जब भक्त ने भगवान के चरण धोए! 🛶🙏 | रामायण भाग 6 #shorts",
        "ledger_title": "केवट की अनूठी भक्ति: जब भक्त ने भगवान के चरण धोकर गंगा पार कराया",
        "hook": "गंगा तट पर एक साधारण नाविक केवट ने स्वयं मर्यादा पुरुषोत्तम श्री राम को अपनी नाव में बैठाने से मना कर दिया!",
        "description": (
            "गंगा तट पर एक साधारण नाविक केवट ने स्वयं प्रभु श्री राम को अपनी नाव में बैठाने से मना कर दिया—क्योंकि उसे डर था कि "
            "कहीं प्रभु की चरण-धूल से उसकी लकड़ी की नाव भी अहिल्या की भांति उड़ न जाए! भगवान श्री राम मुस्कुराए और भक्त को काठ की कठौती में "
            "अपने पांव पखारने का अनूठा सौभाग्य दिया।\n\n"
            "गंगा पार कर प्रभु पंचवटी पधारे—पर आगे किस मायावी राक्षसी ने कुटिया पर संकट बुलाया? जानिए भाग 7 में!\n\n"
            "🔔 भाग 7 देखने के लिए @itihasasaga को अभी सब्सक्राइब और फॉलो करें!\n\n"
            "📜 प्रामाणिक स्रोत: श्रीरामचरितमानस (अयोध्याकाण्ड) एवं वाल्मीकि रामायण\n\n"
            "#ramayana #kevat #shreeram #ganga #bhakti #panchavati #itihasasaga #sanatandharma #shorts #reels"
        ),
        "tags": ["रामायण", "केवट भक्ति", "श्री राम", "गंगा", "पंचवटी", "ramayana", "kevat", "itihasa saga", "shorts"],
    },
}


def publish_episode(ep_id: str):
    cfg = META_CATALOG[ep_id]
    video_path = cfg["video"]
    if not video_path.exists():
        raise FileNotFoundError(f"Missing master video: {video_path}")

    print(f"🚀 Publishing {ep_id}: {video_path} ({video_path.stat().st_size / (1024*1024):.2f} MB)")
    yt_id = upload_to_youtube(video_path, cfg["title"], cfg["description"], cfg["tags"], lang="hi", privacy="public")
    yt_res = {"success": bool(yt_id), "youtube_video_id": yt_id, "url": f"https://youtube.com/shorts/{yt_id}"}

    meta = MetaReelUploader()
    caption = f"{cfg['title']}\n\n{cfg['description']}"
    ig_id = meta.publish_instagram_reel(video_path, caption)
    fb_id = meta.publish_facebook_reel(video_path, caption)
    meta_res = {"instagram_media_id": ig_id, "facebook_video_id": fb_id}

    smm = SocialMediaManagerAgent()
    audit = smm.verify_publication_status(ep_id, yt_res, meta_res)
    if audit.get("certified_published"):
        EpisodicLedger.mark_completed(ep_id)
        OriginalityGuard.save_script_to_history(
            script_id=ep_id,
            title_hindi=cfg["ledger_title"],
            hook_hindi=cfg["hook"],
            full_script=cfg["description"],
        )

    print(f"\n=== PUBLISH RECEIPT ({ep_id}) ===")
    print(json.dumps(audit, indent=2, ensure_ascii=False))
    if not audit.get("certified_published"):
        sys.exit(1)


if __name__ == "__main__":
    for ep in (sys.argv[1:] or ["ramayana_ep05"]):
        publish_episode(ep)
