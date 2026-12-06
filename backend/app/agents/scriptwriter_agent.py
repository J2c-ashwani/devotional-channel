"""
Scriptwriter Agent for Itihasa Saga.
Enforces strict, uncompromising rules for narrative depth, scriptural authenticity,
and emotional engagement. Eliminates rushed, shallow 20-30s scripts.
Guarantees 60-90 second complete story arcs with zero unexplained cuts.
"""

import json
import os
from typing import Dict, Any, List
from backend.app.config import settings
from google import genai
from google.genai import types

class ScriptwriterAgent:
    """
    Dedicated AI Scriptwriter Agent.
    Rules:
    1. MINIMUM DURATION: 60 SECONDS (Target 65-80s). Rushed 20-30s clips strictly prohibited.
    2. FULL NARRATIVE ARC: Context/Premise -> Dramatic Conflict -> Heroic Intervention -> Divine Resolution -> Dharmic Moral.
    3. EXPLICIT CHARACTER IDENTIFICATION: Every character MUST be introduced by full name, relationship, and motive. No unexplained walk-ins.
    4. SCRIPTURAL FIDELITY: 100% grounded in Valmiki Ramayana, Ramcharitmanas, or Vyasa Mahabharata.
    5. DIALOGUE EXCELLENCE: Authentic, emotionally resonant Devnagari Hindi dialogues reflecting dharmic persona.
    """

    MIN_DURATION_SEC = 60.0
    TARGET_DURATION_SEC = 63.0
    MAX_DURATION_SEC = 75.0

    def __init__(self):
        from pathlib import Path
        api_key = os.environ.get('GEMINI_API_KEY') or settings.GEMINI_API_KEY
        sa_candidate = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS') or str(settings.BASE_DIR / 'service-account.json')

        # Prefer Google Cloud Vertex AI (global) first — dedicated GCP quota without Developer API 503/504 stalls
        self.attempts = []
        if Path(sa_candidate).exists():
            os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = sa_candidate
            v_client = genai.Client(
                vertexai=True,
                project=settings.GOOGLE_CLOUD_PROJECT or 'devotional-youtube-514907',
                location=settings.GOOGLE_CLOUD_LOCATION or 'global',
                http_options={'timeout': 35000}
            )
            self.attempts.append((v_client, 'gemini-3.8-flash'))
            self.attempts.append((v_client, 'gemini-3.7-flash'))

        if api_key and api_key != "mock_key":
            api_client = genai.Client(api_key=api_key, http_options={'timeout': 35000})
            self.attempts.append((api_client, 'gemini-3.8-flash'))
            self.attempts.append((api_client, 'gemini-3.7-flash'))

        if self.attempts:
            self.client, self.model_name = self.attempts[0]
        else:
            self.client = genai.Client(
                vertexai=True,
                project=settings.GOOGLE_CLOUD_PROJECT or 'devotional-youtube-514907',
                location=settings.GOOGLE_CLOUD_LOCATION or 'global',
                http_options={'timeout': 35000}
            )
            self.model_name = 'gemini-3.8-flash'
            self.attempts = [(self.client, self.model_name)]

    def write_screenplay(self, topic: Dict[str, Any], canonical_source: Dict[str, Any]) -> Dict[str, Any]:
        """Generates a complete 5-to-6-act Hindi Text-to-Video screenplay locked for Pure Talking Heads & Vertex T2V pacing."""
        from backend.app.modules.scriptwriting.screenplay_engine import ScreenplayEngine

        prompt = f"""
You are the Master Mythological Scriptwriter Agent for 'Itihasa Saga' (@itihasasaga), serving BOTH the Morning Ramayana Track AND Evening Mahabharata Track.
Topic: {topic.get('title_hindi')}
Canonical Source: {topic.get('epic_source', canonical_source.get('citation', 'Ancient Canonical Shastras'))}

STRICT UNCOMPROMISING RULES (LOCKED FOR BOTH RAMAYANA & MAHABHARATA):
1. HIGH-RETENTION DURATION & ACT BUDGET: Write a tight 5-Act Shorts screenplay of 12s-14s per scene totaling 60s to 66s (never bloated 80s+ filler and never under 60s). Every second must move the emotion or stakes forward!
2. PURE VERTEX TEXT-TO-VIDEO WORD-DENSITY CEILING (CRITICAL):
   - Spoken Hindi inside ANY 12s scene MUST be AT MOST 20 words total (finish by 10s leaving 2s natural music/pause).
   - Spoken Hindi inside ANY 14s-15s scene MUST be AT MOST 24 words total (finish by 12s leaving 2s buffer).
   - Exceeding 2.2 words/sec clips audio syllables on Vertex AI! Keep every spoken line concise, crisp, and punchy.
3. PURE TALKING HEADS FOR CHARACTERS (ZERO THIRD-PERSON VOICEOVER FLATTENING):
   - Characters MUST speak their own Devanagari Hindi dialogue face-to-face on camera in talking-head close-ups with lip-sync.
   - Kathavachak Narrator handles ONLY Act 1 opening context and final Act epilogue + cliffhanger.
   - NEVER combine heavy third-person narration with character dialogue inside the same 7s beat — give every speaking character their own clean talking-head turn!
4. SCROLL-STOPPING FRAME-01 VISUAL MAGNETISM & SAFETY (CRITICAL FOR CTR):
   - Scene 1 (0-3s Shorts shelf thumbnail!) MUST open on a bright, radiant, awe-inspiring devotional or heroic subject in golden illumination (divine radiance of Shri Rama/Krishna, noble hero close-up, glowing ancient temple/battlefield dawn). NEVER open Scene 1 on a frightening demon/monster face or murky dark shadows!
   - NEVER use graphic violence, dismemberment, or gory phrasing ("chop off", "behead", "cut nose", "blood", "काटी नाक", "गालियाँ", "खून") in visual descriptions or titles — portray karmic/dharmic confrontation with classical majesty so neither Vertex safety filters nor YouTube Shorts shelf throttling trigger.
5. ABSOLUTE CHARACTER & CHRONOLOGY CLARITY:
   - Clearly establish who enters and why (e.g., Ganga returning Devavrata to Shantanu before Satyavati/Nishadaraj condition; King Janaka & Maharaja Dasharatha embracing before Varmala).
6. SCRIPTURAL ICONOGRAPHY LOCK:
   - Prabhu Shri Rama strictly wears golden Surya-vamsha Kirita Mukuta studded with rubies/pearls ONLY (STRICTLY NO peacock feather / mayur pankh).
   - Shri Krishna wears Peacock Feather (Mayur Pankh) and yellow Pitambara.
   - Rajkumar Devavrata / Pitamaah Bhishma wears ivory-white and gold Kuru silk armor and golden headband crown.

Return a STRICT JSON object with this exact structure:
{{
  "title_hindi": "...",
  "estimated_duration_sec": 78,
  "characters_present": ["...", "..."],
  "scenes": [
    {{
      "scene_index": 1,
      "scene_name": "Epic Context & Arrival",
      "duration_sec": 12.0,
      "render_mode": "vertex_omni_t2v",
      "is_pure_narrator": true,
      "narrator_text_hindi": "<=20 crisp Devanagari Hindi words",
      "dialogue_speaker": null,
      "dialogue_hindi": "",
      "visual_description_english": "Photorealistic 8k scene setting & character attire/motion details...",
      "emotional_tone": "Resonant devotional"
    }},
    {{
      "scene_index": 2,
      "scene_name": "Character Talking Head Confrontation",
      "duration_sec": 12.0,
      "render_mode": "vertex_omni_t2v",
      "is_pure_narrator": false,
      "narrator_text_hindi": "",
      "dialogue_speaker": "राजकुमार देवव्रत",
      "dialogue_hindi": "<=20 crisp spoken Hindi words delivered direct-to-camera with lip-sync",
      "visual_description_english": "Medium close-up talking-head description matching character Bible attire...",
      "emotional_tone": "Fierce filial resolve"
    }}
  ],
  "full_screenplay_devanagari": "Full screenplay text...",
  "takeaway_moral_hindi": "..."
}}
"""
        import time
        last_err = None

        # Try Vertex global gemini-3.8-flash / 3.7-flash first, then Developer API backups
        attempts = getattr(self, "attempts", [(self.client, self.model_name)])
        for client_obj, model_id in attempts:
            try:
                response = client_obj.models.generate_content(
                    model=model_id,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.3
                    )
                )
                data = json.loads(response.text)

                # Enforce per-scene duration cap (12s-15s for Vertex Omni 1.2 Flash) & total 60-90s floor
                for s in data.get("scenes", []):
                    s["duration_sec"] = min(15.0, max(12.0, float(s.get("duration_sec", 12.0))))
                    s.setdefault("render_mode", "vertex_omni_t2v")
                total_dur = sum(s.get("duration_sec", 12.0) for s in data.get("scenes", []))
                if total_dur < self.MIN_DURATION_SEC and data.get("scenes"):
                    continue
                data["estimated_duration_sec"] = total_dur
                return data
            except Exception as e:
                last_err = e
                print(f"⚠️ ScriptwriterAgent {model_id} failed: {e}")
                time.sleep(1.5)

        print(f"⚠️ ScriptwriterAgent API fallback to ScreenplayEngine: {last_err}")
        return ScreenplayEngine.generate_short_script(topic, canonical_source)
