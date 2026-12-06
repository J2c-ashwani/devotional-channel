from typing import Dict, Any, List

class MetadataGenerator:
    """
    Module L: YouTube SEO & Metadata Generator.
    Produces high-CTR word-safe Hindi titles with series anchoring, rich chaptered descriptions,
    synthetic media disclosures, and tightly targeted track/episode tags.
    """

    @staticmethod
    def _clean_short_hook(title_raw: str, max_chars: int = 58) -> str:
        text = (title_raw or "").replace("#shorts", "").replace("#Shorts", "").strip()
        # Strip trailing episode suffix if caller included one so we format a clean uniform suffix
        for sep in ("| रामायण", "| महाभारत"):
            if sep in text:
                text = text.split(sep, 1)[0].strip()
        # Soften harsh classifier-triggering words while preserving devotional meaning
        replacements = [
            ("काटी रावण की बहन की नाक", "लक्ष्मण द्वारा शूर्पणखा का मानमर्दन"),
            ("काट दिया अपना अंगूठा", "एकलव्य की अद्वितीय गुरु-दक्षिणा"),
            ("सौ गालियाँ", "शिशुपाल के 100 अपराध"),
            ("सौ गालियां", "शिशुपाल के 100 अपराध"),
        ]
        for bad, good in replacements:
            text = text.replace(bad, good)
        if len(text) <= max_chars:
            return text.rstrip(" |:-")
        # Word-boundary truncation (prefer breaking before ':' or '—' or last space)
        for delim in (":", "—", " - "):
            if delim in text[: max_chars + 1]:
                head = text.split(delim, 1)[0].strip()
                if len(head) >= 18:
                    return head.rstrip(" |:-")
        cut = text[:max_chars].rsplit(" ", 1)[0].strip()
        return (cut or text[:max_chars]).rstrip(" |:-")

    @staticmethod
    def _build_targeted_tags(topic_data: Dict[str, Any], track: str, source_name: str) -> List[str]:
        title = (topic_data.get("title_hindi") or "").lower()
        is_ramayana = track == "RAMAYANA" or "ramayana" in source_name.lower()
        is_shiva = "शिव" in title or "नीलकंठ" in title or "shiva" in source_name.lower()

        if is_ramayana:
            tags = [
                "Ramayana", "Valmiki Ramayana", "Ramayana in Hindi", "Jai Shri Ram",
                "Ramayan Shorts", "Ramcharitmanas", "Sanatan Dharma", "Hindi Mythology",
                "Itihasa Saga", "Devotional Shorts",
            ]
            keyword_map = [
                (("हनुमान", "बजरंगबली", "समुद्र", "संजीवनी"), ["Hanuman Ji", "Bajrangbali", "Shri Hanuman"]),
                (("सीता", "विवाह", "जनक", "वाटिका"), ["Mata Sita", "Sita Ram"]),
                (("जटायु",), ["Jatayu", "Aranya Kanda"]),
                (("शबरी",), ["Mata Shabari", "Ram Bhakti"]),
                (("लक्ष्मण", "मेघनाद"), ["Lakshmana", "Yuddha Kanda"]),
                (("रावण", "लंका", "विभीषण"), ["Lanka Dahan", "Ravana"]),
                (("सेतु",), ["Rama Setu", "Ram Setu"]),
                (("केवट", "गंगा"), ["Kevat", "Ram Bhakti"]),
            ]
        elif is_shiva:
            tags = [
                "Shiva Purana", "Har Har Mahadev", "Mahadev", "Bholenath",
                "Neelkantha", "Sanatan Dharma", "Hindi Mythology", "Itihasa Saga",
                "Devotional Shorts", "Pauranik Katha",
            ]
            keyword_map = []
        else:
            tags = [
                "Mahabharat", "Mahabharat in Hindi", "Shri Krishna", "Bhagavad Gita",
                "Mahabharat Shorts", "Kurukshetra", "Sanatan Dharma", "Hindi Mythology",
                "Itihasa Saga", "Pauranik Gatha",
            ]
            keyword_map = [
                (("कर्ण", "रंगभूमि"), ["Suryaputra Karna", "Karna vs Arjuna"]),
                (("अर्जुन", "गांडीव", "जयद्रथ"), ["Arjuna", "Dhanurdhar Arjuna"]),
                (("भीष्म", "शांतनु", "देवव्रत"), ["Bhishma Pitamah", "Bhishma Pratigya"]),
                (("द्रौपदी", "चीरहरण", "स्वयंवर"), ["Draupadi", "Hastinapur"]),
                (("अभिमन्यु", "चक्रव्यूह"), ["Abhimanyu", "Chakravyuha"]),
                (("शकुनि", "द्यूत"), ["Shakuni", "Mahabharat Katha"]),
                (("शिशुपाल", "सुदर्शन"), ["Sudarshan Chakra", "Dwarkadhish"]),
                (("गीता", "विश्वरूप"), ["Geeta Updesh", "Vishwaroopa"]),
                (("घटोत्कच",), ["Ghatotkacha", "Mahabharat War"]),
            ]

        for needles, extra in keyword_map:
            if any(n in title for n in needles):
                for item in extra:
                    if item not in tags:
                        tags.append(item)
        return tags[:15]

    @classmethod
    def generate_metadata(
        cls,
        topic_data: Dict[str, Any],
        script_data: Dict[str, Any],
        canonical_source: Dict[str, Any],
        format_type: str = "SHORT"
    ) -> Dict[str, Any]:
        title_raw = topic_data.get("title_hindi", "")
        source_name = canonical_source.get("epic_name", "प्रामाणिक सनातन धर्म ग्रंथ")
        source_edition = canonical_source.get("source_edition", "प्रामाणिक सार्वजनिक संस्करण")
        track = (topic_data.get("track") or "").upper()
        ep_num = topic_data.get("episode_num", "")

        if format_type == "SHORT":
            is_ram = track == "RAMAYANA" or ("ramayana" in source_name.lower() and track != "MAHABHARATA")
            is_shiva = "शिव" in title_raw or "नीलकंठ" in title_raw
            emoji = "🙏🏹" if is_ram else ("🔱🙏" if is_shiva else "⚔️🔥")
            if str(ep_num).isdigit():
                epic_hi = "रामायण" if is_ram else "महाभारत"
                suffix = f"{emoji} | {epic_hi} भाग {ep_num} #shorts"
                hook = cls._clean_short_hook(title_raw, max_chars=max(32, 92 - len(suffix) - 1))
                title_hindi = f"{hook} {suffix}"
            else:
                hook = cls._clean_short_hook(title_raw, max_chars=74)
                title_hindi = f"{hook} {emoji} #shorts"
        elif len(title_raw) > 95:
            title_hindi = title_raw[:92].rsplit(" ", 1)[0] + "..."
        else:
            title_hindi = title_raw

        # Rich compliant description built from spoken scenes if available
        synopsis = (
            script_data.get("full_screenplay_devanagari")
            or script_data.get("narrative_body_hindi")
            or ""
        ).strip()[:360]
        next_hint = f"🔔 भाग {int(ep_num) + 1} देखने के लिए @itihasasaga को अभी सब्सक्राइब और फॉलो करें!" if str(ep_num).isdigit() else "🔔 @itihasasaga को अभी सब्सक्राइब और फॉलो करें!"
        hashtags = (
            "#ramayana #shreeram #jaishriram #ayodhya #matasita #itihasasaga #sanatandharma #shorts #reels"
            if (track == "RAMAYANA" or ("ramayana" in source_name.lower() and track != "MAHABHARATA"))
            else "#mahabharata #krishna #bhishma #kurukshetra #hastinapur #itihasasaga #sanatandharma #shorts #reels"
        )

        description_lines = [
            "॥ श्री हरिः शरणम् ॥",
            "",
            f"🚩 {title_hindi}",
            "",
            "कथा संक्षेप:",
            f"{synopsis}",
            "",
            next_hint,
            "",
            "📜 प्रामाणिक संदर्भ एवं स्रोत (Scriptural Source Grounding):",
            f"यह गाथा {source_name} पर आधारित है ({source_edition})।",
            "हमारा उद्देश्य भारतीय महाकाव्यों और सनातन इतिहास के सत्य एवं दार्शनिक संदेश को प्रामाणिकता और सम्मान के साथ प्रस्तुत करना है।",
            "",
            "⚖️ YouTube Altered & Synthetic Media Disclosure (यूट्यूब नीति अनुपालन):",
            "यह वीडियो आधुनिक AI सिनेमैटिक विज़ुअलाइज़ेशन तकनीकों के माध्यम से निर्मित एक मूल कलात्मक प्रस्तुति है।",
            "",
            hashtags,
        ]

        # Add chapter timestamps if long-form
        chapters = []
        if format_type == "LONG_FORM":
            chapters = [
                {"timestamp": "00:00", "title": "प्रस्तावना एवं धर्म संकट"},
                {"timestamp": "01:15", "title": "कुरुक्षेत्र का शांत दृश्य"},
                {"timestamp": "03:40", "title": "पितामह भीष्म का उपदेश"},
                {"timestamp": "06:20", "title": "राजधर्म और द्रौपदी का प्रश्न"},
                {"timestamp": "08:10", "title": "अंतिम मुक्ति और उपसंहार"}
            ]
            chapter_text = ["", "⏱️ अध्याय (Chapters):"]
            for ch in chapters:
                chapter_text.append(f"{ch['timestamp']} - {ch['title']}")
            description_lines = description_lines[:6] + chapter_text + description_lines[6:]

        description_hindi = "\n".join(description_lines)
        tags = cls._build_targeted_tags(topic_data, track=track, source_name=source_name)

        return {
            "title_hindi": title_hindi,
            "description_hindi": description_hindi,
            "tags": tags,
            "category_id": "27",  # Education / Animation
            "made_for_kids": False,
            "has_altered_or_synthetic_content": True,
            "chapters": chapters
        }
