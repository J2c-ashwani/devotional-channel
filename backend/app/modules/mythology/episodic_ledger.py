"""
Episodic Ledger for Itihasa Saga.
Tracks the chronological narrative progression of:
1. The Ramayana Arc (Morning 7:00 AM IST)
2. The Mahabharata Arc (Evening 6:30 PM IST)
Ensures 100% automated, uninterrupted episodic continuity.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
import pytz

BASE_DIR = Path(__file__).resolve().parents[4]
STORAGE_DIR = BASE_DIR / "storage"
PROGRESS_FILE = STORAGE_DIR / "episodic_progress.json"
GCS_STATE_BUCKET = "itihasa-saga-storage-514907"
GCS_STATE_BLOB = "state/episodic_progress.json"

RAMAYANA_SERIES: List[Dict[str, Any]] = [
    {
        "id": "ramayana_ep01",
        "episode_num": 1,
        "track": "RAMAYANA",
        "title_hindi": "श्री राम का धनुर्भंग: जब मिथिला में शिव का पिनाक धनुष टूटा",
        "title_english": "Dhanurbhanga: Lord Rama Lifts the Pinaka Bow of Shiva in Mithila",
        "epic_source": "Valmiki Ramayana (Bala Kanda Sarga 66-67)",
        "completed": True  # Episode 1 is already published!
    },
    {
        "id": "ramayana_ep02",
        "episode_num": 2,
        "track": "RAMAYANA",
        "title_hindi": "भगवान परशुराम का मिथिला में आगमन: पिनाक टूटने पर भीषण क्रोध और लक्ष्मण संवाद",
        "title_english": "The Wrath of Bhagwan Parashurama: The Earth-Shaking Confrontation at Mithila",
        "epic_source": "Valmiki Ramayana (Bala Kanda Sarga 74-76)",
        "completed": False
    },
    {
        "id": "ramayana_ep03",
        "episode_num": 3,
        "track": "RAMAYANA",
        "title_hindi": "श्री राम और माता सीता का दिव्य विवाह: जनकपुरी में आनंदोत्सव और अयोध्या आगमन",
        "title_english": "The Celestial Wedding of Shri Rama and Mata Sita in Mithila",
        "epic_source": "Valmiki Ramayana (Bala Kanda Sarga 77)",
        "completed": False
    },
    {
        "id": "ramayana_ep04",
        "episode_num": 4,
        "track": "RAMAYANA",
        "title_hindi": "मंथरा का कुचक्र और कैकेयी का कोपभवन: अयोध्या के राज्याभिषेक में विनाशकारी षड्यंत्र",
        "title_english": "Manthara's Poison and Kaikeyi's Two Fatal Boons",
        "epic_source": "Valmiki Ramayana (Ayodhya Kanda Sarga 7-12)",
        "completed": False
    },
    {
        "id": "ramayana_ep05",
        "episode_num": 5,
        "track": "RAMAYANA",
        "title_hindi": "श्री राम का वन गमन: सरयू तट पर अयोध्यावासियों का विलाप और निषादराज मिलन",
        "title_english": "Lord Rama Departs for the Forest: The Sorrow of Ayodhya and Meeting Guha",
        "epic_source": "Valmiki Ramayana (Ayodhya Kanda Sarga 45-52)",
        "completed": False
    },
    {
        "id": "ramayana_ep06",
        "episode_num": 6,
        "track": "RAMAYANA",
        "title_hindi": "केवट की अनूठी भक्ति: जब भक्त ने भगवान के चरण धोकर गंगा पार कराया",
        "title_english": "The Devotion of Kevat: Washing the Lotus Feet of the Lord",
        "epic_source": "Ramcharitmanas (Ayodhya Kanda) & Valmiki Ramayana",
        "completed": False
    },
    {
        "id": "ramayana_ep07",
        "episode_num": 7,
        "track": "RAMAYANA",
        "title_hindi": "पंचवटी में शूर्पणखा का मानमर्दन: जब लक्ष्मण ने काटी रावण की बहन की नाक",
        "title_english": "Surpanakha in Panchavati: Lakshmana Cuts the Demoness's Nose",
        "epic_source": "Valmiki Ramayana (Aranya Kanda Sarga 17-19)",
        "completed": False
    },
    {
        "id": "ramayana_ep08",
        "episode_num": 8,
        "track": "RAMAYANA",
        "title_hindi": "मारीच का स्वर्ण मृग कपट और सीता हरण: रावण का छल और लक्ष्मण रेखा का उल्लंघन",
        "title_english": "The Golden Deer Deception and the Abduction of Mata Sita",
        "epic_source": "Valmiki Ramayana (Aranya Kanda Sarga 42-49)",
        "completed": False
    },
    {
        "id": "ramayana_ep09",
        "episode_num": 9,
        "track": "RAMAYANA",
        "title_hindi": "महापराक्रमी जटायु का अंतिम युद्ध: अधर्म के विरुद्ध आकाश में पक्षीराज का बलिदान",
        "title_english": "The Valor of Jatayu: The King of Vultures Fights Ravana in the Sky",
        "epic_source": "Valmiki Ramayana (Aranya Kanda Sarga 50-51)",
        "completed": False
    },
    {
        "id": "ramayana_ep10",
        "episode_num": 10,
        "track": "RAMAYANA",
        "title_hindi": "माता शबरी के जूठे बेर: जब मर्यादा पुरुषोत्तम ने भक्ति को कुल और जाति से ऊपर रखा",
        "title_english": "Mata Shabari's Berries: Devotion Beyond Caste and Status",
        "epic_source": "Valmiki Ramayana (Aranya Kanda Sarga 74)",
        "completed": False
    },
    {
        "id": "ramayana_ep11",
        "episode_num": 11,
        "track": "RAMAYANA",
        "title_hindi": "श्री राम और बजरंगबली हनुमान का प्रथम मिलन: ऋष्यमूक पर्वत पर भक्ति की शुरुआत",
        "title_english": "First Meeting of Shri Rama and Hanuman at Rishyamukha",
        "epic_source": "Valmiki Ramayana (Kishkindha Kanda Sarga 3-4)",
        "completed": False
    },
    {
        "id": "ramayana_ep12",
        "episode_num": 12,
        "track": "RAMAYANA",
        "title_hindi": "किष्किंधा में सुग्रीव मैत्री और बालि वध: धर्म व मित्रता की अग्निपरीक्षा",
        "title_english": "Alliance with Sugriva and the Fall of Vali",
        "epic_source": "Valmiki Ramayana (Kishkindha Kanda Sarga 5-18)",
        "completed": False
    },
    {
        "id": "ramayana_ep13",
        "episode_num": 13,
        "track": "RAMAYANA",
        "title_hindi": "जामवंत द्वारा हनुमान को शक्ति का स्मरण: जब सोई हुई असीम ऊर्जा जाग उठी",
        "title_english": "Jambavan Awakens Hanuman's Forgotten Cosmic Strength",
        "epic_source": "Valmiki Ramayana (Kishkindha Kanda Sarga 66)",
        "completed": False
    },
    {
        "id": "ramayana_ep14",
        "episode_num": 14,
        "track": "RAMAYANA",
        "title_hindi": "हनुमान जी का महासमुद्र लंघन और सुरसा परीक्षा: बुद्धि और बल का अद्भुत संगम",
        "title_english": "Hanuman's Leap Across the Ocean and the Test of Surasa",
        "epic_source": "Valmiki Ramayana (Sundara Kanda Sarga 1)",
        "completed": False
    },
    {
        "id": "ramayana_ep15",
        "episode_num": 15,
        "track": "RAMAYANA",
        "title_hindi": "अशोक वाटिका में माता सीता और हनुमान भेंट: श्री राम की मुद्रिका का भावुक क्षण",
        "title_english": "Hanuman Meets Mata Sita in Ashoka Vatika",
        "epic_source": "Valmiki Ramayana (Sundara Kanda Sarga 30-36)",
        "completed": False
    },
    {
        "id": "ramayana_ep16",
        "episode_num": 16,
        "track": "RAMAYANA",
        "title_hindi": "लंका दहन: जब बजरंगबली ने रावण के अभिमान को अग्नि में भस्म कर दिया",
        "title_english": "Lanka Dahan: Hanuman Sets Ravan's Golden City Ablaze",
        "epic_source": "Valmiki Ramayana (Sundara Kanda Sarga 52-54)",
        "completed": False
    },
    {
        "id": "ramayana_ep17",
        "episode_num": 17,
        "track": "RAMAYANA",
        "title_hindi": "विभीषण शरणागति: जब रावण के भाई ने अधर्म त्यागकर श्री राम की शरण ली",
        "title_english": "Vibhishana Seeks Refuge at the Feet of Shri Rama",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 17-19)",
        "completed": False
    },
    {
        "id": "ramayana_ep18",
        "episode_num": 18,
        "track": "RAMAYANA",
        "title_hindi": "राम सेतु निर्माण: जब नल-नील के हाथों श्री राम नाम से समुद्र पर तैरने लगे पत्थर",
        "title_english": "Building the Rama Setu Across the Mighty Ocean",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 22)",
        "completed": False
    },
    {
        "id": "ramayana_ep19",
        "episode_num": 19,
        "track": "RAMAYANA",
        "title_hindi": "अंगद का रावण दरबार में अडिग पांव: जब पूरा लंका बल भी न हिला सका धर्म का संकल्प",
        "title_english": "Angada's Unshakeable Foot in Ravana's Court",
        "epic_source": "Ramcharitmanas (Lanka Kanda) & Valmiki Ramayana",
        "completed": False
    },
    {
        "id": "ramayana_ep20",
        "episode_num": 20,
        "track": "RAMAYANA",
        "title_hindi": "लक्ष्मण शक्ति और संजीवनी बूटी: जब हनुमान पूरा द्रोणागिरि पर्वत उठा लाए",
        "title_english": "Hanuman Carries the Sanjeevani Mountain for Lakshmana",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 74)",
        "completed": False
    },
    {
        "id": "ramayana_ep21",
        "episode_num": 21,
        "track": "RAMAYANA",
        "title_hindi": "कुंभकर्ण का जागरण और वीरगति: अधर्म के पक्ष में लड़ने की विडंबना",
        "title_english": "Awakening of Kumbhakarna and His Final Stand",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 60-67)",
        "completed": False
    },
    {
        "id": "ramayana_ep22",
        "episode_num": 22,
        "track": "RAMAYANA",
        "title_hindi": "मेघनाद का मायावी युद्ध और लक्ष्मण द्वारा इंद्रजीत वध: सत्य की अमोघ विजय",
        "title_english": "Lakshmana Defeats Indrajit in the Battle of Lanka",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 89-90)",
        "completed": False
    },
    {
        "id": "ramayana_ep23",
        "episode_num": 23,
        "track": "RAMAYANA",
        "title_hindi": "आदित्य हृदय स्तोत्र और रावण वध: जब ब्रह्मबाण से हुआ अहंकार का अंत",
        "title_english": "Aditya Hridayam and the Fall of Ravana",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 105-108)",
        "completed": False
    },
    {
        "id": "ramayana_ep24",
        "episode_num": 24,
        "track": "RAMAYANA",
        "title_hindi": "अयोध्या में श्री राम का भव्य राज्याभिषेक और दीपावली का दिव्य आगमन",
        "title_english": "Return to Ayodhya: Shri Rama's Coronation and Diwali",
        "epic_source": "Valmiki Ramayana (Yuddha Kanda Sarga 128)",
        "completed": False
    },
    {
        "id": "ramayana_ep25",
        "episode_num": 25,
        "track": "RAMAYANA",
        "title_hindi": "श्री राम राज्याभिषेक में हनुमान का हृदय चीरकर दर्शन: भक्ति की अमर पराकाष्ठा",
        "title_english": "Hanuman Reveals Shri Rama and Mata Sita in His Heart",
        "epic_source": "Ramcharitmanas (Uttara Kanda Traditional Katha)",
        "completed": False
    }
]

MAHABHARATA_SERIES: List[Dict[str, Any]] = [
    {
        "id": "mahabharata_ep01",
        "episode_num": 1,
        "track": "MAHABHARATA",
        "title_hindi": "माँ गंगा का त्याग और देवव्रत का जन्म: जब राजा शांतनु ने तोड़ा अपना वचन",
        "title_english": "The Sacrifice of Goddess Ganga and the Birth of Devavrata (Bhishma)",
        "epic_source": "Mahabharata (Adi Parva - Sambhava Parva Adhyaya 96-98)",
        "completed": False
    },
    {
        "id": "mahabharata_ep02",
        "episode_num": 2,
        "track": "MAHABHARATA",
        "title_hindi": "देवव्रत की 'भीष्म प्रतिज्ञा': पिता के सुख के लिए आजीवन ब्रह्मचर्य और राज्य का त्याग",
        "title_english": "The Terrible Vow of Bhishma: Renouncing the Throne for Father's Happiness",
        "epic_source": "Mahabharata (Adi Parva Adhyaya 100)",
        "completed": False
    },
    {
        "id": "mahabharata_ep03",
        "episode_num": 3,
        "track": "MAHABHARATA",
        "title_hindi": "एकलव्य की गुरु-दक्षिणा: जब निष्ठावान शिष्य ने मुस्कुराते हुए काट दिया अपना अंगूठा",
        "title_english": "The Guru-Dakshina of Eklavya: Severing the Right Thumb for Dronacharya",
        "epic_source": "Mahabharata (Adi Parva - Sambhava Parva Adhyaya 132)",
        "completed": False
    },
    {
        "id": "mahabharata_ep04",
        "episode_num": 4,
        "track": "MAHABHARATA",
        "title_hindi": "रंगभूमि में महारथी कर्ण का प्राकट्य: अर्जुन को चुनौती और दुर्योधन द्वारा अंगराज का तिलक",
        "title_english": "The Emergence of Karna: Challenging Arjuna in the Hastinapur Arena",
        "epic_source": "Mahabharata (Adi Parva Adhyaya 135-138)",
        "completed": False
    },
    {
        "id": "mahabharata_ep05",
        "episode_num": 5,
        "track": "MAHABHARATA",
        "title_hindi": "लाक्षागृह का षड्यंत्र: जब जलते महल से सुरंग बनाकर जीवित निकले पांडव",
        "title_english": "The House of Lac (Lakshagriha): The Pandavas' Secret Escape from Fire",
        "epic_source": "Mahabharata (Adi Parva - Jatugriha Parva Adhyaya 141-150)",
        "completed": False
    },
    {
        "id": "mahabharata_ep06",
        "episode_num": 6,
        "track": "MAHABHARATA",
        "title_hindi": "द्रौपदी स्वयंवर: अर्जुन का अद्वितीय मत्स्य-वेध और महारथी कर्ण की विवशता",
        "title_english": "Draupadi's Swayamvara: Arjuna Pierces the Eye of the Rotating Fish",
        "epic_source": "Mahabharata (Adi Parva - Vaivahika Parva Adhyaya 176-189)",
        "completed": False
    },
    {
        "id": "mahabharata_ep07",
        "episode_num": 7,
        "track": "MAHABHARATA",
        "title_hindi": "राजसूय यज्ञ और शिशुपाल के 100 अपराध: भगवान श्री कृष्ण का सुदर्शन चक्र प्रहार",
        "title_english": "Shishupala's 100 Sins: Lord Krishna Unleashes the Sudarshana Chakra",
        "epic_source": "Mahabharata (Sabha Parva - Shishupala-vadha Parva Adhyaya 36-45)",
        "completed": False
    },
    {
        "id": "mahabharata_ep08",
        "episode_num": 8,
        "track": "MAHABHARATA",
        "title_hindi": "शकुनि का कपटी द्यूत क्रीड़ा: जब धर्मराज युधिष्ठिर ने दांव पर लगा दिया सब कुछ",
        "title_english": "The Dice Game of Shakuni: The Ruin of the Pandavas in the Royal Court",
        "epic_source": "Mahabharata (Sabha Parva - Dyuta Parva Adhyaya 58-65)",
        "completed": False
    },
    {
        "id": "mahabharata_ep09",
        "episode_num": 9,
        "track": "MAHABHARATA",
        "title_hindi": "कुरुसभा में द्रौपदी चीरहरण: जब मौन रहे भीष्म-द्रोण और भगवान कृष्ण ने बढ़ाया चीर",
        "title_english": "The Disrobing of Draupadi: Divine Protection from Lord Krishna",
        "epic_source": "Mahabharata (Sabha Parva - Dyuta Parva Adhyaya 67-69)",
        "completed": False
    },
    {
        "id": "mahabharata_ep10",
        "episode_num": 10,
        "track": "MAHABHARATA",
        "title_hindi": "कुरुक्षेत्र में गीता ज्ञान: जब विषादग्रस्त अर्जुन को भगवान कृष्ण ने दिखाया विश्वरूप",
        "title_english": "The Cosmic Vision of the Gita: Lord Krishna Reveals the Vishwaroopa to Arjuna",
        "epic_source": "Mahabharata (Bhishma Parva - Bhagavad Gita Adhyaya 11)",
        "completed": False
    },
    {
        "id": "mahabharata_ep11",
        "episode_num": 11,
        "track": "MAHABHARATA",
        "title_hindi": "पितामह भीष्म की शरशैया और अर्जुन का गंगा-बाण: कुरुक्षेत्र का सबसे करुण क्षण",
        "title_english": "Bhishma on the Bed of Arrows and Arjuna Pierces Earth for Water",
        "epic_source": "Mahabharata (Bhishma Parva Adhyaya 119-121)",
        "completed": False
    },
    {
        "id": "mahabharata_ep12",
        "episode_num": 12,
        "track": "MAHABHARATA",
        "title_hindi": "चक्रव्यूह में महावीर अभिमन्यु का अद्वितीय पराक्रम: सात महारथियों से अकेला युद्ध",
        "title_english": "Heroic Abhimanyu Enters the Chakravyuha Alone",
        "epic_source": "Mahabharata (Drona Parva Adhyaya 35-49)",
        "completed": False
    },
    {
        "id": "mahabharata_ep13",
        "episode_num": 13,
        "track": "MAHABHARATA",
        "title_hindi": "अभिमन्यु वध पर अर्जुन की प्रचंड प्रतिज्ञा और श्री कृष्ण की अद्भुत लीला",
        "title_english": "Arjuna's Vow and Krishna's Sunset Maya to Slay Jayadratha",
        "epic_source": "Mahabharata (Drona Parva Adhyaya 73-146)",
        "completed": False
    },
    {
        "id": "mahabharata_ep14",
        "episode_num": 14,
        "track": "MAHABHARATA",
        "title_hindi": "कुरुक्षेत्र की 14वीं रात्रि: जब घटोत्कच ने किया कौरव सेना में प्रलय और वासव शक्ति का त्याग",
        "title_english": "Ghatotkacha's Supreme Sacrifice on the 14th Night",
        "epic_source": "Mahabharata (Drona Parva Adhyaya 179-180)",
        "completed": False
    },
    {
        "id": "mahabharata_ep15",
        "episode_num": 15,
        "track": "MAHABHARATA",
        "title_hindi": "अश्वत्थामा हतो नरो वा कुंजरो वा: गुरु द्रोणाचार्य के पतन का धर्मसंकट",
        "title_english": "The Fall of Dronacharya: The Turning Point of Dharma",
        "epic_source": "Mahabharata (Drona Parva Adhyaya 190)",
        "completed": False
    },
    {
        "id": "mahabharata_ep16",
        "episode_num": 16,
        "track": "MAHABHARATA",
        "title_hindi": "महारथी कर्ण और अर्जुन का महासंग्राम: जब धरती ने निगल लिया कर्ण के रथ का पहिया",
        "title_english": "The Final Duel of Karna and Arjuna at Kurukshetra",
        "epic_source": "Mahabharata (Karna Parva Adhyaya 90-91)",
        "completed": False
    },
    {
        "id": "mahabharata_ep17",
        "episode_num": 17,
        "track": "MAHABHARATA",
        "title_hindi": "भीम और दुर्योधन का निर्णायक गदा युद्ध: जंघा पर प्रहार और अधर्म का अंत",
        "title_english": "Final Mace Duel Between Bhima and Duryodhana",
        "epic_source": "Mahabharata (Shalya Parva Adhyaya 57-61)",
        "completed": False
    },
    {
        "id": "mahabharata_ep18",
        "episode_num": 18,
        "track": "MAHABHARATA",
        "title_hindi": "अश्वत्थामा का ब्रह्मास्त्र और गर्भ में परीक्षित की श्री कृष्ण द्वारा रक्षा",
        "title_english": "Ashwatthama's Brahmastra and Krishna Saving Parikshit",
        "epic_source": "Mahabharata (Sauptika Parva Adhyaya 13-16)",
        "completed": False
    },
    {
        "id": "mahabharata_ep19",
        "episode_num": 19,
        "track": "MAHABHARATA",
        "title_hindi": "विदुर नीति और धृतराष्ट्र का वैराग्य: सत्ता से ऊपर आत्मज्ञान की शिक्षा",
        "title_english": "Vidura Niti: Eternal Wisdom Before the War",
        "epic_source": "Mahabharata (Udyoga Parva Adhyaya 33-40)",
        "completed": False
    },
    {
        "id": "mahabharata_ep20",
        "episode_num": 20,
        "track": "MAHABHARATA",
        "title_hindi": "शांति पर्व में पितामह भीष्म द्वारा युधिष्ठिर को राजधर्म व मोक्षधर्म का अंतिम उपदेश",
        "title_english": "Bhishma's Final Discourse on Rajdharma in Shanti Parva",
        "epic_source": "Mahabharata (Shanti Parva Adhyaya 56)",
        "completed": False
    }
]

class EpisodicLedger:
    @staticmethod
    def _should_sync_gcs() -> bool:
        return not bool(os.environ.get("PYTEST_CURRENT_TEST"))

    @classmethod
    def _load_progress(cls) -> Dict[str, Any]:
        local_data: Dict[str, Any] = {"completed_ids": ["ramayana_ep01"], "daily_slots": {}}
        if PROGRESS_FILE.exists():
            try:
                with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
                    parsed = json.load(f)
                    if isinstance(parsed, dict):
                        local_data = parsed
            except Exception:
                pass

        if cls._should_sync_gcs():
            try:
                from google.cloud import storage
                sc = storage.Client(project=os.environ.get("GOOGLE_CLOUD_PROJECT", "devotional-youtube-514907"))
                blob = sc.bucket(GCS_STATE_BUCKET).blob(GCS_STATE_BLOB)
                if blob.exists():
                    remote_data = json.loads(blob.download_as_text(encoding="utf-8"))
                    merged_ids = list(dict.fromkeys(
                        list(local_data.get("completed_ids", [])) + list(remote_data.get("completed_ids", []))
                    ))
                    merged_slots = {**remote_data.get("daily_slots", {}), **local_data.get("daily_slots", {})}
                    local_data["completed_ids"] = merged_ids
                    local_data["daily_slots"] = merged_slots
                    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
                    PROGRESS_FILE.write_text(json.dumps(local_data, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception:
                pass
        return local_data

    @classmethod
    def _save_progress(cls, data: Dict[str, Any]):
        STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, ensure_ascii=False, indent=2)
        with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
            f.write(payload)
        if cls._should_sync_gcs():
            try:
                from google.cloud import storage
                sc = storage.Client(project=os.environ.get("GOOGLE_CLOUD_PROJECT", "devotional-youtube-514907"))
                sc.bucket(GCS_STATE_BUCKET).blob(GCS_STATE_BLOB).upload_from_string(payload, content_type="application/json")
            except Exception:
                pass

    @classmethod
    def get_today_slot_key(cls, track: str) -> str:
        ist = pytz.timezone("Asia/Kolkata")
        return f"{datetime.now(ist).strftime('%Y-%m-%d')}_{track.upper()}"

    @classmethod
    def has_published_slot_today(cls, track: str) -> Optional[str]:
        progress = cls._load_progress()
        return progress.get("daily_slots", {}).get(cls.get_today_slot_key(track))

    @classmethod
    def mark_slot_published(cls, track: str, topic_id: str):
        progress = cls._load_progress()
        slots = progress.setdefault("daily_slots", {})
        slots[cls.get_today_slot_key(track)] = topic_id
        cls._save_progress(progress)

    @classmethod
    def get_next_topic(cls, track: str = "RAMAYANA") -> Dict[str, Any]:
        progress = cls._load_progress()
        completed = set(progress.get("completed_ids", []))

        series = RAMAYANA_SERIES if track.upper() == "RAMAYANA" else MAHABHARATA_SERIES
        for ep in series:
            if ep["id"] not in completed:
                return {
                    "id": ep["id"],
                    "title_hindi": ep["title_hindi"],
                    "title_english": ep["title_english"],
                    "epic_source": ep["epic_source"],
                    "format_type": "SHORT",
                    "track": ep["track"],
                    "episode_num": ep["episode_num"]
                }
        # Fail-closed guard: never silently loop back to Part 1 and re-post an already published episode!
        raise RuntimeError(
            f"All catalogued episodes in track '{track}' are already marked completed; "
            "refusing to silently loop back to Episode 1. Add more episodes to EpisodicLedger."
        )

    @classmethod
    def is_completed(cls, topic_id: str) -> bool:
        progress = cls._load_progress()
        return topic_id in progress.get("completed_ids", [])

    @classmethod
    def mark_completed(cls, topic_id: str):
        progress = cls._load_progress()
        completed = progress.get("completed_ids", [])
        if topic_id not in completed:
            completed.append(topic_id)
            progress["completed_ids"] = completed
            cls._save_progress(progress)
            print(f"📖 Episodic Ledger: Marked {topic_id} as completed!")
