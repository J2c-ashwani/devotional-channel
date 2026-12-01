import uuid
from typing import Dict, Any, List, Optional
from backend.app.modules.mythology.source_library import SourceLibrary

class ScreenplayEngine:
    """
    Module C (Enhanced): Advanced Hindi Dramatic Screenplay Generator.
    Crafts classical 4-act and 5-act structures in natural conversational Hindi.
    Eliminates all filler phrases; hooks viewer in 0–2 seconds.
    """

    @classmethod
    def generate_short_script(cls, topic_data: Dict[str, Any], canonical_source: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates a 65-75 second 5-act high-impact Shorts screenplay.
        Structure:
        - Act 1 (0-13s): The impossible tension hook & location premise.
        - Act 2 (13-27s): The divine challenge & conflict escalation.
        - Act 3 (27-43s): The heroic intervention & iconic character dialogue.
        - Act 4 (43-57s): The divine revelation & resolution of crisis.
        - Act 5 (57-70s): Sacred celebration, shankh conch & next episode hook.
        """
        topic_title = topic_data.get("title_hindi", "")
        
        if "मंथरा" in topic_title or "कैकेयी" in topic_title or "कोपभवन" in topic_title:
            opening_hook = "अयोध्या में श्रीराम के राज्याभिषेक की तैयारी थी, पर मंथरा के विषैले शब्दों ने महल का भाग्य बदल दिया!"
            narrative_body = "महारानी कैकेयी कोपभवन में आभूषण त्यागकर बैठ गईं और व्याकुल राजा दशरथ उनके चरणों में आ गिरे!"
            climax = "कैकेयी ने अपने दोनों वरदान मांगे—प्रथम, भरत को राजगद्दी मिले, और द्वितीय, श्रीराम चौदह वर्ष के लिए वन जाएं!"
            resolution = "अपने वचन से बंधे महाराज दशरथ मूर्च्छित हो गए, पर मर्यादा पुरुषोत्तम श्रीराम ने मुस्कुराकर वनवास स्वीकार कर लिया!"
            conclusion = "क्या अयोध्यावासी श्रीराम को जाने देंगे? जानिए अगले भाग में! इतिहास सागा को अभी फॉलो करें!"
            dialogue = [
                {"speaker": "रानी कैकेयी", "line": "महाराज! भरत को राजगद्दी और श्रीराम को चौदह वर्ष का वनवास दीजिए!"},
                {"speaker": "प्रभु श्री राम", "line": "पिता का वचन निभाना ही पुत्र का सबसे बड़ा धर्म है।"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "Ayodhya Celebration Interrupted", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": True, "narrator_text_hindi": opening_hook, "visual_description_english": "Festive ancient Ayodhya palace with lamps dimming as Manthara whispers poison into Queen Kaikeyi's ear"},
                {"scene_index": 2, "scene_name": "Manthara Talking Head", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "मंथरा", "dialogue_hindi": "महारानी! राम राजा बने तो भरत उनका दास बनेगा! अब अपने पुत्र का अधिकार मांगो!", "visual_description_english": "Shrewd palace maidservant Manthara whispering urgently to Queen Kaikeyi inside gilded chamber"},
                {"scene_index": 3, "scene_name": "Kaikeyi Talking Head in Kopabhavan", "duration_sec": 15.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "रानी कैकेयी", "dialogue_hindi": "महाराज! भरत को राजगद्दी और राम को चौदह वर्ष का वनवास दीजिए!", "visual_description_english": "Queen Kaikeyi sitting defiantly on the bare floor of Kopabhavan demanding the two fatal boons from heartbroken Emperor Dasharatha"},
                {"scene_index": 4, "scene_name": "Dasharatha Pleading", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "महाराज दशरथ", "dialogue_hindi": "कैकेयी! मेरे प्राण ले लो, पर मेरी आँखों के तारे राम को वन मत भेजो!", "visual_description_english": "Aged silver-bearded Emperor Dasharatha weeping silently with folded hands in devastation"},
                {"scene_index": 5, "scene_name": "Shri Rama Serenity", "duration_sec": 15.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "प्रभु श्री राम", "dialogue_hindi": "पिताजी! आपका सत्य वचन व्यर्थ नहीं जाएगा—मैं आज ही वन जाऊँगा!", "visual_description_english": "Serene Prince Rama wearing golden Surya-vamsha Kirita Mukuta crown bowing humbly with calm resolve"},
                {"scene_index": 6, "scene_name": "Outro & Exile Hook", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": True, "narrator_text_hindi": conclusion, "visual_description_english": "Shri Rama in saffron hermit robes walking out of Ayodhya gates as Sita and Lakshmana follow amidst crying citizens"}
            ]
            duration = 78.0
        elif "एकलव्य" in topic_title or "गुरु-दक्षिणा" in topic_title:
            opening_hook = "जब गुरु द्रोणाचार्य ने वनवासी बालक एकलव्य को धनुर्विद्या सिखाने से मना किया, तो उसने हार नहीं मानी!"
            narrative_body = "जंगल में गुरु द्रोण की मिट्टी की मूर्ति बनाकर एकलव्य ने ऐसी साधना की कि संसार का सर्वश्रेष्ठ धनुर्धर बन गया!"
            climax = "गुरु द्रोण ने वचन पूरा करने को गुरु-दक्षिणा में उसका दायां अंगूठा मांग लिया—और एकलव्य मुस्कुरा उठा!"
            resolution = "बिना एक क्षण सोचे, एकलव्य ने अपना दायां अंगूठा काटकर गुरु चरणों में अर्पित कर दिया!"
            conclusion = "ऐसी अद्वितीय गुरु-भक्ति अमर हो गई! आगे रंगभूमि में किसने अर्जुन को चुनौती दी? जानिए भाग 4 में!"
            dialogue = [
                {"speaker": "एकलव्य", "line": "गुरुदेव! यह अंगूठा क्या, आपकी सेवा में मेरे प्राण भी समर्पित हैं!"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "Eklavya Rejected Hook", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": True, "narrator_text_hindi": opening_hook, "visual_description_english": "Young humble forest tribal youth Eklavya bowing before royal Guru Dronacharya at Hastinapur ashram courtyard"},
                {"scene_index": 2, "scene_name": "Clay Idol Devotion", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": True, "narrator_text_hindi": narrative_body, "visual_description_english": "Forest clearing illuminated by sacred fire where Eklavya practices archery before a flower-garlanded clay idol of Guru Drona"},
                {"scene_index": 3, "scene_name": "Arjuna Astounded", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "गुरु द्रोणाचार्य", "dialogue_hindi": "एकलव्य! यदि मैं तुम्हारा गुरु हूँ, तो मुझे अपनी गुरु-दक्षिणा दो!", "visual_description_english": "Sage Guru Dronacharya standing in the twilight forest with Arjuna watching Eklavya calmly"},
                {"scene_index": 4, "scene_name": "The Demand", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "गुरु द्रोणाचार्य", "dialogue_hindi": "हे वीर! गुरु-दक्षिणा में मुझे अपने दाहिने हाथ का अंगूठा दे दो!", "visual_description_english": "Close-up of grave white-bearded Guru Dronacharya speaking solemnly in forest torchlight"},
                {"scene_index": 5, "scene_name": "Eklavya Supreme Sacrifice", "duration_sec": 15.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": False, "narrator_text_hindi": "", "dialogue_speaker": "एकलव्य", "dialogue_hindi": "गुरुदेव! आपने मुझे शिष्य माना, यही मेरा सौभाग्य है—लीजिए मेरी गुरु-दक्षिणा!", "visual_description_english": "Heroic radiant Eklavya smiling tearfully with deep spiritual devotion as he offers his right thumb without hesitation"},
                {"scene_index": 6, "scene_name": "Tribute & Karna Hook", "duration_sec": 12.0, "render_mode": "vertex_omni_t2v", "is_pure_narrator": True, "narrator_text_hindi": conclusion, "visual_description_english": "Sacred temple Shankh resonance over Hastinapur arena glowing at sunrise teasing warrior Karna's arrival"}
            ]
            duration = 75.0
        elif "वन गमन" in topic_title or "निषादराज मिलन" in topic_title or "सरयू तट" in topic_title:
            return cls._build_omni_episode(
                "वन गमन का करुण दृश्य! पिता के वचन हेतु श्री राम, सीता और लक्ष्मण अयोध्या से चल दिए!",
                "सरयू तट पर रोते अयोध्यावासियों को छोड़ श्री राम श्रृंगवेरपुर में अपने सखा निषादराज गुह से मिले।",
                "निषादराज गुह ने भावुक होकर राज्य अर्पित किया, पर प्रभु श्री राम ने वनवास धर्म का वचन दोहराया।",
                "लक्ष्मण और निषादराज रातभर जागकर सोते हुए श्री राम के मर्म को याद कर सनातन धर्म पर संवाद करते रहे।",
                "अगले प्रातः वे गंगा पार करेंगे—किस नाविक ने प्रभु के चरण धोए बिना नाव पर बैठाने से मना किया? जानिए भाग 6 में!",
                [
                    (1, "Ayodhya Departure", 12.0, True, "पिता के वचन हेतु श्री राम, सीता और लक्ष्मण अयोध्या से वन की ओर चल दिए!", None, "", "Prince Shri Rama wearing Surya-vamsha Kirita Mukuta golden crown walking serenely in saffron hermit robes with Mata Sita and Lakshmana past weeping citizens of Ayodhya at dawn"),
                    (2, "Saryu Farewell", 12.0, True, "सरयू तट पर शोकमग्न नगरवासियों को शांत कर प्रभु श्री राम श्रृंगवेरपुर पहुँचे।", None, "", "Golden mist rising off the sacred river Saryu as weeping Ayodhya devotees bow from the shore toward departing Shri Rama"),
                    (3, "Guha Welcomes Rama", 15.0, False, "", "निषादराज गुह", "हे प्रभु! यह सारा राज्य आपका ही है—कृपया कुटिया में ही विश्राम कीजिए!", "Close-up talking head of loyal tribal chieftain Nishadaraj Guha with silver-streaked beard folded hands in deep devotion looking at Shri Rama under twilight forest canopy"),
                    (4, "Shri Rama Reassures Guha", 15.0, False, "", "प्रभु श्री राम", "मित्र गुह! चौदह वर्ष का वनवास पिता का आदेश है, मैं केवल कंद-मूल ही ग्रहण करूँगा।", "Close-up talking head of serene Prince Shri Rama wearing golden Surya-vamsha Kirita Mukuta crown speaking gently with compassionate smile to Guha"),
                    (5, "Vigil Beside Ganga", 12.0, False, "", "लक्ष्मण", "भैया राम बिना कारण दुःख सह रहे हैं—परंतु सत्य और धर्म कभी नहीं हारते!", "Night firelight close-up talking head of youthful prince Lakshmana speaking earnestly to Guha on holy river bank while Rama rests quietly in background"),
                    (6, "Kevat Hook Outro", 12.0, True, "आगे किस भक्त ने चरण धोए बिना श्री राम को गंगा पार नहीं कराया? जानिए भाग 6 में!", None, "", "Sunrise breaking over wide glistening holy river Ganga with a humble wooden wooden ferry boat waiting near the ghat and sacred Shankh sound")
                ],
                [{"speaker": "निषादराज गुह", "line": "हे प्रभु! यह सारा राज्य आपका ही है!"}, {"speaker": "प्रभु श्री राम", "line": "चौदह वर्ष का वनवास पिता का सत्य वचन है।"}],
            )
        elif "केवट" in topic_title or "चरण धोकर" in topic_title:
            return cls._build_omni_episode(
                "गंगा तट पर अद्भुत लीला! एक साधारण नाविक केवट ने स्वयं भगवान श्री राम को नाव पर बैठाने से मना कर दिया!",
                "केवट ने कहा—प्रभु के चरणों की धूल से पत्थर अहिल्या बन गई, मेरी लकड़ी की नाव भी स्त्री बन गई तो परिवार कैसे पालूँगा?",
                "मर्यादा पुरुषोत्तम श्री राम मुस्कुराए और भक्त की शर्त मानकर काठ की कठौती में अपने दिव्य चरण पखारने दिए!",
                "गंगा पार करने के बाद जब सीता माता ने उतराई देनी चाही, तो केवट ने चरणों में गिरकर केवल भक्ति वरदान मांगी!",
                "भक्त और भगवान का यह प्रेम अमर हो गया! आगे पंचवटी में किस राक्षसी ने मर्यादा तोड़ी? जानिए भाग 7 में!",
                [
                    (1, "Ganga Ghat Arrival", 12.0, True, "गंगा तट पर एक साधारण नाविक केवट ने प्रभु श्री राम को नाव पर बैठाने से मना कर दिया!", None, "", "Golden sunrise on wide holy river Ganga as Shri Rama, Mata Sita and Lakshmana approach a humble wooden ferry boat"),
                    (2, "Kevat Playful Condition", 15.0, False, "", "भक्त केवट", "प्रभु! आपकी चरण-धूल से पत्थर स्त्री बन गया! पहले अपने पांव धोने दीजिए, तभी नाव पर बैठाऊँगा!", "Close-up talking head of humble devotional boatman Kevat bowing playfully with tearful devotion on the river bank speaking clearly to Shri Rama"),
                    (3, "Rama Smiles & Consents", 12.0, False, "", "प्रभु श्री राम", "हे भक्त! जैसा तुम्हें उचित लगे वैसा ही करो—शीघ्र हमें गंगा पार करा दो!", "Close-up talking head of smiling radiant Shri Rama in saffron robes and Surya-vamsha Kirita Mukuta golden crown looking affectionately at Kevat"),
                    (4, "Washing Divine Feet", 15.0, True, "भगवान श्री राम मुस्कुराए और भक्त ने काठ की कठौती में प्रभु के पांव पखारकर चरणामृत पी लिया!", None, "", "Joyful boatman Kevat gently pouring sacred Ganga water in a wooden basin over the lotus feet of Shri Rama as Mata Sita smiles in golden-crimson glow"),
                    (5, "Kevat Refuses Gold", 12.0, False, "", "भक्त केवट", "हे प्रभु! एक ही जाति के हम दोनों पार उतारने वाले हैं—मुझे धन नहीं, बस आपकी भक्ति चाहिए!", "Close-up talking head of Kevat folding hands humbly before Mata Sita and Shri Rama on opposite river bank refusing the offered golden ring"),
                    (6, "Panchavati Hook", 12.0, True, "भक्त की उतराई से तीनों लोक धन्य हुए! आगे पंचवटी में क्या संकट आया? जानिए भाग 7 में!", None, "", "Golden twilight over lush ancient Panchavati forest hermitage by the Godavari river as distant temple Shankh echoes")
                ],
                [{"speaker": "भक्त केवट", "line": "पहले चरण धोने दीजिए प्रभु, तभी नाव पर बैठाऊँगा!"}, {"speaker": "प्रभु श्री राम", "line": "हे भक्त! जैसा तुम्हें उचित लगे वैसा ही करो!"}],
            )
        elif "शूर्पणखा" in topic_title or "पंचवटी" in topic_title:
            return cls._build_omni_episode(
                "पंचवटी की शांत कुटिया में लंकेश्वर रावण की बहन शूर्पणखा ने माया रचकर श्री राम के समक्ष विवाह प्रस्ताव रखा!",
                "श्री राम ने मर्यादा समझाकर लक्ष्मण के पास भेजा, पर क्रोधित होकर शूर्पणखा माता सीता को खाने दौड़ी!",
                "तब श्री राम के संकेत पर वीर लक्ष्मण ने तलवार निकालकर अधर्म के प्रतीक शूर्पणखा के नाक और कान काट दिए!",
                "रोती-बिलखती शूर्पणखा लंका जा पहुँची और रावण के अहंकार को ललकारा—यही महाविनाश का कारण बना!",
                "बहन के अपमान का बदला लेने रावण ने कौन-सा कपट रचा? जानिए भाग 8 में!",
                [
                    (1, "Panchavati Arrival", 12.0, True, "पंचवटी की कुटिया में लंकेश्वर रावण की बहन शूर्पणखा ने माया रचकर श्री राम को मोहित करना चाहा!", None, "", "Serene Panchavati bamboo ashram in glowing forest as golden-disguised demoness approaches Shri Rama and Mata Sita"),
                    (2, "Surpanakha Boast", 12.0, False, "", "शूर्पणखा", "हे सुकुमार! मैं रावण की बहन हूँ—इस तपस्विनी को छोड़कर मुझसे विवाह कर लो!", "Close-up talking head of haughty sharp-eyed woman in dark crimson silk addressing Shri Rama arrogantly in forest grove"),
                    (3, "Rama's Upright Reply", 15.0, False, "", "प्रभु श्री राम", "मैं विवाहित हूँ और माता सीता मेरी अर्द्धांगिनी हैं—अधर्म का मार्ग तुरंत त्याग दो!", "Close-up talking head of dignified Prince Shri Rama in hermit robes and golden Surya-vamsha Kirita Mukuta pointing calmly to Mata Sita beside him"),
                    (4, "Lakshmana Action", 15.0, False, "", "वीर लक्ष्मण", "अधर्म की इतनी दुष्टता! पंचवटी की मर्यादा भंग करने का दंड तुम्हें अभी मिलेगा!", "Heroic youthful Lakshmana in hermit silk drawing gleaming celestial sword with blazing protective resolve as the demoness bares fangs toward Sita"),
                    (5, "Warning to Lanka", 12.0, True, "अधर्म का मानमर्दन हुआ और अपमानित शूर्पणखा रावण की लंका की ओर चीखती भागी!", None, "", "Distraught dark silhouette fleeing stormily across twilight skies toward golden towering spires of Lanka"),
                    (6, "Golden Deer Hook", 12.0, True, "बहन के अपमान के बाद रावण ने स्वर्ण मृग का कौन-सा कपट रचा? जानिए भाग 8 में!", None, "", "Mysterious glowing golden deer appearing briefly behind dark forest trees as ominous thunder and Shankh sound echo")
                ],
                [{"speaker": "शूर्पणखा", "line": "हे सुकुमार! मुझसे विवाह कर लो!"}, {"speaker": "वीर लक्ष्मण", "line": "मर्यादा भंग करने का दंड तुम्हें अभी मिलेगा!"}],
            )
        elif "स्वर्ण मृग" in topic_title or "सीता हरण" in topic_title or "लक्ष्मण रेखा" in topic_title:
            return cls._build_omni_episode(
                "पंचवटी में एक मायावी स्वर्ण मृग दिखा—यह राक्षस मारीच और लंकापति रावण का सबसे बड़ा कपट था!",
                "माता सीता की इच्छा पर श्री राम मृग के पीछे गए, और मरते समय मारीच ने राम की आवाज में 'हा लक्ष्मण!' पुकारा!",
                "लक्ष्मण रक्षा-रेखा खींचकर निकले, तभी तपस्वी वेश में रावण आया और भिक्षा के बहाने माता सीता का हरण कर लिया!",
                "आकाश मार्ग से ले जाते समय सीता माता ने अपने आभूषण गिराए—किस महावीर पक्षी ने रावण से युद्ध किया?",
                "आगे पक्षीराज जटायु का वह अंतिम आकाश युद्ध देखिए भाग 9 में!",
                [
                    (1, "Golden Deer Illusion", 12.0, True, "पंचवटी में दिखा अद्भुत स्वर्ण मृग—जो असल में रावण और मायावी मारीच का भयानक छल था!", None, "", "Shimmering magical golden spotted deer leaping gracefully past Panchavati cottage glow as Mata Sita gazes in wonder"),
                    (2, "Maricha Deceptive Cry", 12.0, True, "श्री राम के बाण से गिरे मारीच ने मरते समय छल से पुकारा—'हा लक्ष्मण! हा सीते!'", None, "", "Dark forest clearing where golden deer illusion shatters into demon Maricha struck by golden arrow mimicking Rama's cry"),
                    (3, "Lakshmana Draws Rekha", 15.0, False, "", "वीर लक्ष्मण", "भाभी माँ! यह मायावी छल है! फिर भी मैं यह अभेद्य रेखा खींचकर जाता हूँ—इसे पार मत करना!", "Close-up talking head of anxious loyal Lakshmana bowing before Mata Sita as blazing golden protective Lakshmana Rekha line ignites in earth"),
                    (4, "Ravana Disguised", 15.0, False, "", "रावण (छल रूप)", "हे पुत्री! साधु को रेखा के भीतर से नहीं, बाहर आकर भिक्षा दो—वरना तपस्वी लौट जाएगा!", "Close-up talking head of sly fierce king disguised as orange-robed wandering ascetic speaking menacingly outside the glowing golden line"),
                    (5, "Abduction in Sky", 12.0, True, "रेखा पार करते ही रावण ने पुष्पक विमान में माता सीता का हरण कर लिया और धरती कांप उठी!", None, "", "Stormy dark skies with golden Pushpaka Vimana rising amidst swirling clouds as Mata Sita cries out for Shri Rama"),
                    (6, "Jatayu Hook", 12.0, True, "आकाश में रावण का मार्ग किस महावीर पक्षीराज ने रोका? जानिए भाग 9 में!", None, "", "Enormous glowing golden-winged eagle king soaring fiercely toward dark storm clouds with mighty Shankh resonance")
                ],
                [{"speaker": "वीर लक्ष्मण", "line": "मैं यह अभेद्य रेखा खींचता हूँ—इसे पार मत करना!"}, {"speaker": "रावण", "line": "बाहर आकर भिक्षा दो!"}],
            )
        elif "जटायु" in topic_title:
            return cls._build_omni_episode(
                "जब रावण माता सीता को हरकर आकाश मार्ग से ले जा रहा था, तब वृद्ध पक्षीराज जटायु वज्र की भांति टकरा गए!",
                "रावण के रथ और धनुष को टुकड़े-टुकड़े कर जटायु ने अधर्म से जीवन की अंतिम सांस तक संग्राम किया!",
                "अंत में रावण की चंद्रहास तलवार से पंख कटने पर भी जटायु ने प्राण रोके रखे—जब तक श्री राम वहाँ न पहुँचे!",
                "श्री राम ने रोते हुए जटायु को पिता समान गोद में उठाया और अपने हाथों से उनका अंतिम संस्कार किया!",
                "सच्चे धर्मयोद्धा की पहचान संकट में होती है! आगे माता शबरी की अद्भुत भक्ति देखिए भाग 10 में!",
                [
                    (1, "Sky Confrontation", 12.0, True, "माता सीता को आकाश में ले जाते रावण का मार्ग अकेले वृद्ध पक्षीराज जटायु ने रोक लिया!", None, "", "Majestic colossal ancient golden Eagle King Jatayu intercepting dark celestial Pushpaka Vimana amidst dramatic thunderclouds"),
                    (2, "Jatayu Heroic Challenge", 15.0, False, "", "पक्षीराज जटायु", "दुष्ट रावण! मेरे प्राण रहते तू जगतजननी माता सीता को लंका नहीं ले जा सकता—युद्ध कर!", "Intense heroic close-up talking head of ancient noble golden-feathered Eagle King Jatayu shouting defiantly amid swirling clouds"),
                    (3, "Shattering the Chariot", 12.0, True, "वृद्ध जटायु ने अपनी चोंच और पंखों के प्रहार से रावण का दिव्य रथ और धनुष तोड़ डाला!", None, "", "Dramatic mid-air battle as Jatayu smashes Ravana's golden chariot and bows into sparks in sky above green mountains"),
                    (4, "Supreme Sacrifice", 12.0, True, "रावण ने तलवार से जटायु के पंख काट दिए—फिर भी उन्होंने श्री राम के आने तक प्राण नहीं त्यागे!", None, "", "Wounded noble Eagle King descending gently into forest clearing holding onto life in pure devotion"),
                    (5, "Rama Comforts Jatayu", 15.0, False, "", "प्रभु श्री राम", "हे तात जटायु! आपने सीता के लिए प्राण न्योछावर कर दिए—संसार युगों तक आपके बलिदान को पूजेगा!", "Tender emotional close-up talking head of tearful Shri Rama wearing Surya-vamsha Kirita Mukuta cradling wounded noble Jatayu gently in forest twilight"),
                    (6, "Shabari Hook", 12.0, True, "जटायु के मोक्ष के बाद श्री राम किस भक्त के जूठे बेर खाने पहुँचे? जानिए भाग 10 में!", None, "", "Peaceful sunlit ancient forest ashram path by calm Pampa lake as distant devotional temple Shankh sounds")
                ],
                [{"speaker": "पक्षीराज जटायु", "line": "मेरे प्राण रहते तू माता सीता को लंका नहीं ले जा सकता!"}, {"speaker": "प्रभु श्री राम", "line": "संसार युगों तक आपके बलिदान को पूजेगा!"}],
            )
        elif "शबरी" in topic_title:
            return cls._build_omni_episode(
                "बरसों से गुरु मतंग के वचन पर विश्वास कर वृद्ध माता शबरी हर सुबह श्री राम के स्वागत में पथ पर फूल बिछाती थीं!",
                "एक दिन स्वयं भगवान श्री राम और लक्ष्मण उनकी कुटिया पधारे—शबरी की आँखों से प्रेमाश्रु बह निकले!",
                "माता शबरी चख-चख कर केवल मीठे बेर प्रभु को देती गईं, और श्री राम बड़े प्रेम से जूठे बेर खाते रहे!",
                "प्रभु ने संदेश दिया कि ईश्वर कुल या धन नहीं, केवल निश्छल प्रेम और भक्ति के नौ रूप देखते हैं!",
                "संपूर्ण रामायण मर्यादा और भक्ति का दिव्य संगम है—ऐसी ही गाथाओं के लिए @itihasasaga अभी सब्सक्राइब करें!",
                [
                    (1, "Shabari's Long Wait", 12.0, True, "वर्षों से माता शबरी हर सुबह प्रभु श्री राम के आने की प्रतीक्षा में कुटिया के रास्ते पर फूल बिछाती थीं!", None, "", "Graceful elderly forest hermit woman Mata Shabari in simple earthy cotton saree sweeping ashram path and laying fresh lotus petals at dawn"),
                    (2, "Shri Rama Arrives", 12.0, True, "एक प्रातः उनकी प्रतीक्षा पूर्ण हुई—स्वयं प्रभु श्री राम और लक्ष्मण कुटिया के द्वार आ खड़े हुए!", None, "", "Radiant Shri Rama wearing royal Surya-vamsha Kirita Mukuta golden crown and Lakshmana stepping serenely into humble flower-lined ashram"),
                    (3, "Shabari Welcomes Tearfully", 15.0, False, "", "माता शबरी", "हे मेरे राम! मैं तो अधम नारी हूँ—पर आज मेरी वर्षों की प्रतीक्षा सार्थक हो गई, ये मीठे बेर लीजिए!", "Emotional close-up talking head of weeping joyful elderly Mata Shabari holding woven basket of forest berries out reverently to Shri Rama"),
                    (4, "Rama Relishes the Berries", 15.0, False, "", "प्रभु श्री राम", "माँ! तुम्हारे प्रेम से चखे इन बेरों जैसा स्वाद स्वर्ग के अमृत में भी नहीं—केवल भक्ति ही मुझे प्रिय है!", "Heartwarming close-up talking head of smiling compassionate Shri Rama eating the berries with infinite love looking deeply at Shabari"),
                    (5, "Navadha Bhakti", 12.0, True, "प्रभु ने माता शबरी को नवधा भक्ति का परम उपदेश दिया और उन्हें परमधाम प्राप्त हुआ!", None, "", "Lakshmana bowing reverently while divine golden radiance surrounds Mata Shabari and Shri Rama in tranquil ashram"),
                    (6, "Series Finale Outro", 12.0, True, "भगवान केवल सच्ची भक्ति के भूखे हैं! ऐसे ही दिव्य प्रसंगों के लिए @itihasasaga को अभी फॉलो करें!", None, "", "Majestic radiant Bharatvarsha temples and sacred sunbeams glowing with temple bells and resounding sacred Shankh conch")
                ],
                [{"speaker": "माता शबरी", "line": "मेरी वर्षों की प्रतीक्षा सार्थक हो गई प्रभु!"}, {"speaker": "प्रभु श्री राम", "line": "तुम्हारे प्रेम से चखे इन बेरों जैसा स्वाद अमृत में भी नहीं!"}],
            )
        elif "रंगभूमि" in topic_title or "अंगराज" in topic_title or "महारथी कर्ण" in topic_title:
            return cls._build_omni_episode(
                "हस्तिनापुर की भव्य रंगभूमि में जब अर्जुन ने अद्भुत धनुर्विद्या दिखाई, तभी सूर्यपुत्र महारथी कर्ण ने प्रवेश किया!",
                "कवच-कुंडल धारण किए कर्ण ने अर्जुन की सभी कलाएँ दोहरा दीं और उन्हें द्वंद्व की खुली चुनौती दे डाली!",
                "तब कृपाचार्य ने कुल पूछा—और कुल के अपमान पर क्रोधित दुर्योधन ने कर्ण को तुरंत अंग देश का राजा बना दिया!",
                "एक मित्र ने मान बचाया तो कर्ण ने भी जीवनभर मित्रता निभाने का अटल वचन दे दिया!",
                "पांडवों के विरुद्ध कौन-सा गुप्त षड्यंत्र रचा गया—जलता लाक्षागृह! जानिए भाग 5 में!",
                [
                    (1, "Hastinapur Arena Fanfare", 12.0, True, "हस्तिनापुर की रंगभूमि में अर्जुन के पराक्रम के बीच एक दिव्य कवच-कुंडलधारी महावीर ने प्रवेश किया!", None, "", "Colossal royal Hastinapur amphitheater packed with spectators as radiant warrior Karna in golden Kavacha armor enters gates"),
                    (2, "Karna Challenges Arjuna", 15.0, False, "", "महारथी कर्ण", "हे अर्जुन! जो पराक्रम तुमने दिखाया वह मैं अभी दोहरा सकता हूँ—साहस हो तो मुझसे द्वंद्व युद्ध करो!", "Heroic close-up talking head of radiant golden-armored Surya-putra Karna with glowing Kundala earrings raising bow boldly toward Arjuna"),
                    (3, "Lineage Insult", 12.0, True, "पर राजकुल न होने के कारण भीम और कृपाचार्य ने कर्ण के वंश का भरी सभा में अपमान किया!", None, "", "Sneering Bhima and stern Kripacharya confronting humiliated noble Karna in center of arena as royal court watches"),
                    (4, "Duryodhana Crowns Karna", 15.0, False, "", "दुर्योधन", "यदि राजा से ही युद्ध होता है—तो आज अभी मैं कर्ण को अंग देश का सम्राट घोषित करता हूँ!", "Intense talking-head close-up of proud Duryodhana pouring sacred golden crown water over Karna's head proclaiming him Angaraj loudly"),
                    (5, "Eternal Friendship", 15.0, False, "", "अंगराज कर्ण", "मित्र दुर्योधन! तुमने जो सम्मान आज मुझे दिया है, उसका ऋण मैं जीवन की अंतिम सांस तक चुकाऊँगा!", "Emotional loyal talking head of crowned Angaraj Karna gripping Duryodhana's hand with blazing gratitude under sunlit banners"),
                    (6, "Lakshagriha Hook", 12.0, True, "आगे पांडवों को जलाने के लिए कौन-सा गुप्त लाक्षागृह रचा गया? जानिए भाग 5 में!", None, "", "Dark flickering torchlit hallway of wax-and-lac palace teasing fiery trap in ominous twilight with deep temple Shankh")
                ],
                [{"speaker": "महारथी कर्ण", "line": "साहस हो तो मुझसे द्वंद्व युद्ध करो अर्जुन!"}, {"speaker": "अंगराज कर्ण", "line": "मित्रता का ऋण मैं जीवन की अंतिम सांस तक चुकाऊँगा!"}],
            )
        elif "लाक्षागृह" in topic_title or "वारणावत" in topic_title:
            return cls._build_omni_episode(
                "कौरवों ने पांडवों और माता कुंती को जीवित जलाने के लिए वारणावत में घी और लाख से एक महल बनवाया!",
                "महात्मा विदुर के गुप्त संकेत से धर्मराज युधिष्ठिर ने जान लिया कि यह सुंदर महल एक मृत्युजाल है!",
                "पांडवों ने चुपचाप महल के नीचे एक गुप्त सुरंग खुदवाई—और अमावस की रात खुद आग लगाकर निकल भागे!",
                "भीम ने माता कुंती और चारों भाइयों को बचाया, जबकि हस्तिनापुर ने मान लिया कि पांडव भस्म हो गए!",
                "आगे भटकते पांडवों में किस वीर ने द्रौपदी स्वयंवर की असंभव मछली वेधी? जानिए भाग 6 में!",
                [
                    (1, "The Palace of Lac", 12.0, True, "दुर्योधन ने पांडवों को जीवित भस्म करने हेतु वारणावत में घी और लाख का भव्य महल बनवाया!", None, "", "Ornate glowing ancient palace built secretly with flammable golden resin and lac torches in dark Varnavata night"),
                    (2, "Yudhishthira Discovers Trap", 15.0, False, "", "धर्मराज युधिष्ठिर", "भाइयों! विदुर काका का संकेत सच निकला—यह महल लाख का बना है, पर शत्रु को इसकी भनक न लगे!", "Tense whispering close-up talking head of calm wise Yudhishthira pointing subtly to palace walls speaking quietly to brothers inside chamber"),
                    (3, "Secret Tunnel Dug", 12.0, True, "पांडवों ने खनक के साथ कई रातों तक महल के भीतर से गंगा तट तक गुप्त सुरंग तैयार की!", None, "", "Secret dimly lit earthen tunnel carved quietly underneath stone floor leading outward beneath dark trees"),
                    (4, "Escape Through Flames", 15.0, False, "", "महाबली भीम", "माँ कुंती और भाइयों! अब समय आ गया है—सुरंग के रास्ते शीघ्र निकल चलिए, सारा महल भस्म होगा!", "Muscular heroic close-up talking head of mighty Bhima carrying burning torch and guiding mother Kunti & Pandavas calmly toward escape tunnel"),
                    (5, "Mansion in Ashes", 12.0, True, "भीषण लपटों में लाक्षागृह जलकर राख हो गया, पर पांचों पांडव सुरक्षित बाहर निकल आए!", None, "", "Towering blazing palace collapsing in fiery sparks while five shadows emerge safely along misty forest river bank"),
                    (6, "Draupadi Swayamvara Hook", 12.0, True, "जीवित बचे पांडवों ने किस स्वयंवर में घूमती मछली की आँख वेधी? जानिए भाग 6 में!", None, "", "Golden suspended rotating fish target gleaming high above boiling oil cauldron at twilight with ringing Shankh")
                ],
                [{"speaker": "धर्मराज युधिष्ठिर", "line": "यह महल लाख का बना है—गुप्त सुरंग तैयार करो!"}, {"speaker": "महाबली भीम", "line": "सुरंग के रास्ते शीघ्र निकल चलिए!"}],
            )
        elif "द्रौपदी स्वयंवर" in topic_title or "मत्स्य-वेध" in topic_title:
            return cls._build_omni_episode(
                "पांचाल की सभा में शर्त असंभव थी—नीचे तेल में परछाई देख ऊपर घूमती मछली की आँख में बाण भेदना!",
                "बड़े-बड़े राजा धनुष न उठा सके और कर्ण को कुल के नाम पर द्रौपदी ने रोक दिया—सभा स्तब्ध रह गई!",
                "तभी ब्राह्मण वेश में युवा अर्जुन आगे बढ़े, धनुष उठाया और एक ही बाण से घूमती मछली वेध दी!",
                "जयजयकार गूंज उठी और राजकुमारी द्रौपदी ने मुस्कुराते हुए दिव्य वरमाला अर्जुन के गले में डाल दी!",
                "आगे इंद्रप्रस्थ के राजसूय यज्ञ में शिशुपाल के सौ अपराध पूरे होने पर क्या हुआ? जानिए भाग 7 में!",
                [
                    (1, "Impossible Swayamvara", 12.0, True, "पांचाल सभा में शर्त थी—नीचे तेल में देख ऊपर घूमती मछली की आँख में बाण चलाना!", None, "", "Grand royal Kampilya court looking upward at spinning golden mechanical fish over cauldron of oil and massive divine bow"),
                    (2, "Kings Fail", 12.0, True, "महारथी राजा धनुष तक न हिला सके और पूरी राजसभा में गहरा सन्नाटा छा गया!", None, "", "Dejected kings stepping back from heavy bow as King Drupada watches anxiously from royal throne"),
                    (3, "Draupadi Challenge", 15.0, False, "", "राजकुमारी द्रौपदी", "क्या संपूर्ण आर्यावर्त में कोई ऐसा वीर नहीं जो इस लक्ष्य को भेद सके? ब्रह्मतेज ही आगे बढ़े!", "Graceful radiant close-up talking head of Princess Draupadi in crimson-gold silk holding fragrant garland speaking crisply to assembled kings"),
                    (4, "Arjuna Vow", 15.0, False, "", "धनुर्धर अर्जुन", "प्रभु श्री कृष्ण के स्मरण के साथ आज अधर्म का अहंकार टूटेगा—यह बाण सत्य पर चलेगा!", "Focused heroic close-up talking head of humble-disguised young archer Arjuna lifting gigantic bow smoothly gazing straight down at oil reflection"),
                    (5, "Target Pierced & Varmala", 12.0, True, "सन्नाटे को चीरते एक ही बाण ने मछली वेध दी—और द्रौपदी ने अर्जुन को वरमाला पहना दी!", None, "", "Golden arrow splitting the spinning overhead target cleanly while rose petals rain and smiling Draupadi garlands victorious Arjuna"),
                    (6, "Shishupala Hook", 12.0, True, "आगे राजसूय यज्ञ में सौ गालियाँ देने वाले शिशुपाल का वध कैसे हुआ? जानिए भाग 7 में!", None, "", "Spinning radiant golden Sudarshana Chakra aura rising over Indraprastha assembly with thunderous temple Shankh")
                ],
                [{"speaker": "राजकुमारी द्रौपदी", "line": "क्या कोई वीर नहीं जो यह लक्ष्य भेद सके?"}, {"speaker": "धनुर्धर अर्जुन", "line": "यह बाण धर्म और सत्य के बल पर चलेगा!"}],
            )
        elif "शिशुपाल" in topic_title or "सुदर्शन" in topic_title:
            return cls._build_omni_episode(
                "इंद्रप्रस्थ के राजसूय यज्ञ में श्री कृष्ण का प्रथम पूजन देख चेदिराज शिशुपाल ईर्ष्या से भड़क उठा!",
                "माता की प्रतिज्ञा के कारण भगवान कृष्ण ने उसके एक, दो नहीं—पूरे निन्यानवे अपमान मुस्कराकर सहे!",
                "पर जैसे ही शिशुपाल ने सौवां अपशब्द कहा, भगवान श्री कृष्ण ने शांत स्वर में चेताया—'अब तेरा पाप पूर्ण हुआ!'",
                "अंगुली पर सुदर्शन चक्र प्रकट हुआ और क्षण भर में भरी सभा के सामने शिशुपाल का वध हो गया!",
                "इसके बाद पांडवों से छीनने को शकुनि ने कौन-सा कपटी द्यूत खेला? जानिए भाग 8 में!",
                [
                    (1, "Rajasuya Sabha", 12.0, True, "इंद्रप्रस्थ के राजसूय यज्ञ में श्री कृष्ण का प्रथम सम्मान देख शिशुपाल क्रोध से भर उठा!", None, "", "Splendid golden Indraprastha royal hall with kings assembled as jealous king Shishupala rises angrily pointing toward Lord Krishna"),
                    (2, "Shishupala Insults", 15.0, False, "", "शिशुपाल", "हे ग्वाले कृष्ण! इतने बड़े राजाओं के बीच पूजा के योग्य तुम कैसे हो गए? तुम तो कायर हो!", "Aggressive close-up talking head of arrogant red-robed Shishupala shouting insults harshly across the royal assembly"),
                    (3, "Krishna Counts to 100", 15.0, False, "", "भगवान श्री कृष्ण", "शिशुपाल! तेरी माता को दिए वचन के कारण मैंने तेरे सौ अपराध क्षमा किए—पर अब घड़ा भर चुका है!", "Radiant serene close-up talking head of dark-cloud complexioned Lord Krishna wearing Peacock Feather Mayur Pankh and yellow Pitambara glowing softly with divine warning"),
                    (4, "Sudarshana Chakra", 12.0, True, "सौवां अपशब्द सुनते ही श्री कृष्ण के तर्जनी से तेजस्वी सुदर्शन चक्र प्रकाश बनकर छूट पड़ा!", None, "", "Incandescent spinning fiery golden Sudarshana Chakra erupting from Lord Krishna's raised index finger lighting whole hall"),
                    (5, "Silence & Justice", 12.0, True, "एक क्षण में शिशुपाल का संहार हुआ और भरी सभा ने भगवान श्री कृष्ण का जयघोष किया!", None, "", "Divine light settling calmly as stunned kings fold hands bowing before smiling unperturbed Lord Krishna"),
                    (6, "Shakuni Dice Hook", 12.0, True, "पर इस वैभव को छीनने को मामा शकुनि ने कौन-सा कपट रचा? जानिए भाग 8 में!", None, "", "Sinister ivory dice rolling slowly over velvet table under dark Hastinapur chandelier with deep Shankh roar")
                ],
                [{"speaker": "शिशुपाल", "line": "तुम इतने बड़े राजाओं के बीच पूजा के योग्य नहीं!"}, {"speaker": "भगवान श्री कृष्ण", "line": "अब तेरे सौ अपराध पूर्ण हुए शिशुपाल!"}],
            )
        elif "द्यूत" in topic_title or "शकुनि" in topic_title:
            return cls._build_omni_episode(
                "हस्तिनापुर में युद्ध नहीं, मामा शकुनि के कपटी पासों से पांडवों को बर्बाद करने का द्यूत रचा गया!",
                "शकुनि की उंगलियों पर नाचने वाले पासों के सामने धर्मराज युधिष्ठिर एक-एक कर स्वर्ण और राज्य हारते गए!",
                "आवेश में धर्मराज ने अपने चारों भाइयों को और फिर स्वयं को भी दांव पर लगाकर हार दिया!",
                "सभा में सन्नाटा पसर गया—जब मनुष्य विवेक खो देता है, तो कपट धर्म पर भी हावी हो जाता है!",
                "अंत में जब युधिष्ठिर ने द्रौपदी को दांव पर लगाया, तब कुरुसभा में क्या महापाप हुआ? जानिए भाग 9 में!",
                [
                    (1, "The Rigged Game", 12.0, True, "हस्तिनापुर की कुरुसभा में शकुनि के कपटी पासों के सामने युधिष्ठिर ने द्यूत क्रीड़ा स्वीकार की!", None, "", "Sumptuous shadowed Hastinapur gambling hall with bone dice resting before sly grinning Shakuni and solemn King Yudhishthira"),
                    (2, "Shakuni Taunt", 15.0, False, "", "मामा शकुनि", "आहा भांजे दुर्योधन! धर्मराज एक बार फिर दांव हार गए—अब तो अपना पूरा राज्य ही लगा दो!", "Cunning close-up talking head of sly grinning silver-haired Shakuni rolling glowing ivory dice smoothly across golden cloth"),
                    (3, "Brothers Staked", 12.0, True, "एक के बाद एक धन, महल और चारों महावीर पांडव भाई भी इस कपट के दांव में हार गए!", None, "", "Devastated Arjuna, Bhima, Nakula and Sahadeva removing golden crowns sitting bowed in heavy sorrow"),
                    (4, "Yudhishthira Remorse", 15.0, False, "", "धर्मराज युधिष्ठिर", "हाय! मैंने राजधर्म के भ्रम में अपना सर्वस्व, अपने वीर भाई और स्वयं को भी दांव पर हार दिया!", "Tragic remorseful close-up talking head of head-bowed King Yudhishthira whispering in agony as Vidura begs Dhritarashtra to stop"),
                    (5, "Silence of Elders", 12.0, True, "अंधे सम्राट धृतराष्ट्र मौन रहे और दुर्योधन का अहंकार अट्टहास कर उठा—विनाश निकट था!", None, "", "Shadowy throne of sightless Dhritarashtra and laughing Duryodhana while Pitamaah Bhishma stares downward grimly"),
                    (6, "Chirharan Hook", 12.0, True, "पर जब कुरुसभा में द्रौपदी को बुलाया गया, तब किसने उनकी लाज बचाई? जानिए भाग 9 में!", None, "", "Dark stormy curtains billowing over Kuru court gates with dramatic thunder and booming temple Shankh")
                ],
                [{"speaker": "मामा शकुनि", "line": "धर्मराज एक बार फिर हार गए!"}, {"speaker": "धर्मराज युधिष्ठिर", "line": "मैंने अपना सर्वस्व दांव पर खो दिया!"}],
            )
        elif "चीरहरण" in topic_title or "लाज" in topic_title:
            return cls._build_omni_episode(
                "कुरुसभा का सबसे काला दिन—जब दुशासन ने भरी सभा में महासती द्रौपदी का वस्त्र हरण करने का दुस्साहस किया!",
                "भीष्म, द्रोण और पांचों पांडव सिर झुकाए मौन थे—तब द्रौपदी ने संसार का सहारा छोड़ प्रभु श्री कृष्ण को पुकारा!",
                "'हे द्वारिकानाथ! हे गोविंद! आज मेरी लाज तुम्हारे चरणों में है!'—और प्रभु ने द्वारका से ही चीर बढ़ाना आरंभ किया!",
                "खींचते-खींचते दुशासन थककर बेहोश हो गया, पर अनंत वस्त्रों का ढेर समाप्त न हुआ!",
                "इसी अधर्म के अंत के लिए कुरुक्षेत्र में श्री कृष्ण ने अर्जुन को कौन-सा गीता ज्ञान दिया? जानिए भाग 10 में!",
                [
                    (1, "Dark Hour of Kuru Sabha", 12.0, True, "कुरुसभा में जब कोई भी योद्धा न बोला, तब दुशासन ने द्रौपदी के अपमान का दुस्साहस किया!", None, "", "Tense shadowed Hastinapur assembly where elders look away helplessly as brave proud Draupadi stands encircled"),
                    (2, "Draupadi Appeals to Elders", 15.0, False, "", "महासती द्रौपदी", "पितामह भीष्म! क्या कुरुवंश का धर्म आज मर गया? भरी सभा में एक नारी का यह कैसा न्याय है!", "Fierce emotional close-up talking head of tearful regal Draupadi questioning silent white-robed Bhishma & Drona in royal hall"),
                    (3, "Surrender to Krishna", 15.0, False, "", "द्रौपदी की पुकार", "हे गोविंद! हे द्वारिकावासी कृष्ण! अब इस सभा में कोई मेरा नहीं—आकर मेरी लाज बचाओ!", "Hands folded skyward in pure total surrender, intense close-up talking head of weeping Draupadi shutting her eyes trusting Lord Krishna completely"),
                    (4, "Endless Celestial Cloth", 12.0, True, "द्वारिका से प्रभु की कृपा बरसी—इतना अनंत वस्त्र प्रकट हुआ कि दुशासन थककर गिर पड़ा!", None, "", "Shimmering endless streams of radiant golden, crimson and saffron celestial silk enveloping Draupadi miraculously as stunned enemy collapses"),
                    (5, "Oath of Justice", 12.0, True, "उसी क्षण अनीति के विनाश और महाभारत धर्मयुद्ध की अटल नींव रखी जा चुकी थी!", None, "", "Radiant glowing aura of Lord Krishna nodding solemnly in distant Dwaraka palace over golden lotus altar"),
                    (6, "Gita Hook", 12.0, True, "आगे कुरुक्षेत्र में विषादग्रस्त अर्जुन को प्रभु ने कौन-सा विश्वरूप दिखाया? जानिए भाग 10 में!", None, "", "Sunlight breaking over Kurukshetra battle chariots and golden conch Shankh blowing majestically")
                ],
                [{"speaker": "महासती द्रौपदी", "line": "हे गोविंद! आकर मेरी लाज बचाओ!"}],
            )
        elif "गीता" in topic_title or "विश्वरूप" in topic_title:
            return cls._build_omni_episode(
                "कुरुक्षेत्र के महायुद्ध में अपने ही परिजनों को सामने देख महावीर अर्जुन का गांडीव हाथ से छूट गया!",
                "मोह में डूबे अर्जुन ने युद्ध से मना किया—तब सारथी श्री कृष्ण ने अनंत काल का दिव्य गीता उपदेश दिया!",
                "प्रभु ने अपना विराट विश्वरूप दिखाया, जिसमें समस्त ब्रह्मांड, सूर्य, चंद्रमा और काल समाहित थे!",
                "'कर्मण्येवाधिकारस्ते—फल की चिंता छोड़, धर्म के लिए अपना कर्तव्य निभा!'—अर्जुन का सारा मोह भंग हो गया!",
                "यही अमर श्रीमद्भगवद्गीता आज भी हर मनुष्य को कर्म और धर्म का मार्ग दिखाती है—@itihasasaga को अभी फॉलो करें!",
                [
                    (1, "Kurukshetra Despair", 12.0, True, "कुरुक्षेत्र में अपनों को सामने देख महावीर अर्जुन विषाद में डूब गए और गांडीव गिर पड़ा!", None, "", "Mighty chariots drawn by white steeds on dusty dawn plains of Kurukshetra where trembling Arjuna drops golden Gandiva bow"),
                    (2, "Arjuna Sorrow", 15.0, False, "", "अर्जुन", "हे केशव! अपने ही गुरुजनों और भाइयों का वध कर प्राप्त राज्य से मुझे क्या सुख मिलेगा? मैं युद्ध नहीं करूँगा!", "Distressed emotional close-up talking head of bowed warrior Arjuna speaking earnestly upward to smiling Lord Krishna on chariot seat"),
                    (3, "Krishna Eternal Gita", 15.0, False, "", "भगवान श्री कृष्ण", "पार्थ! आत्मा अजर-अमर है! फल की चिंता त्यागकर धर्म की रक्षा हेतु उठ और कर्म कर!", "Luminous majestic close-up talking head of Lord Krishna wearing Peacock Feather Mayur Pankh & yellow Pitambara gripping white horse reins speaking with cosmic serenity"),
                    (4, "Vishwaroopa Revealed", 12.0, True, "तब भगवान ने अर्जुन को दिव्य चक्षु देकर सहस्र सूर्यों के तेज वाला विराट विश्वरूप दिखाया!", None, "", "Awe-inspiring cosmic celestial multi-armed radiant Vishwaroopa manifestation spanning stars, galaxies and lotus firelight above astonished Arjuna"),
                    (5, "Arjuna Lifts Gandiva", 12.0, True, "सारा मोह नष्ट हो गया—अर्जुन ने गांडीव उठाया और सत्य की विजय का शंखनाद गूंज उठा!", None, "", "Renewed fearless Arjuna bowing tearfully and lifting radiant Gandiva bow as Lord Krishna blows sacred Panchajanya Shankh"),
                    (6, "Series Finale Outro", 12.0, True, "श्रीमद्भगवद्गीता हर युग में जीवन का प्रकाश है! ऐसे ही सनातन इतिहास के लिए @itihasasaga अभी फॉलो करें!", None, "", "Golden rising sun across ancient Bharatvarsha with divine flute notes and resounding temple Shankh conch")
                ],
                [{"speaker": "अर्जुन", "line": "हे केशव! अपनों से मैं युद्ध नहीं करूँगा!"}, {"speaker": "भगवान श्री कृष्ण", "line": "पार्थ! फल की चिंता छोड़, धर्म हेतु कर्म कर!"}],
            )
        elif "परशुराम" in topic_title:
            return cls._build_omni_episode(
                "मिथिला सभा में शिवधनुष टूटते ही धरती कांप उठी—फरसा थामे क्रोधित भगवान परशुराम आ धमके!",
                "परशुराम की गर्जना पर निर्भीक लक्ष्मण मुस्कुरा उठे, जिससे विवाद चरम पर पहुँच गया।",
                "तब शांत प्रभु श्री राम ने हाथ जोड़कर नतमस्तक हो परशुराम जी का हृदय जीत लिया।",
                "श्री राम ने वैष्णव धनुष चढ़ाया और परशुराम जी ने प्रभु का दिव्य स्वरूप पहचानकर प्रणाम किया!",
                "अब जनकपुरी में किस भव्य मंगल उत्सव की तैयारी होगी? जानिए भाग 3 में!",
                [
                    (1, "Parashurama Entry", 12.0, True, "शिवधनुष टूटते ही धरती कांप उठी और क्रोधित भगवान परशुराम मिथिला सभा में पधारे!", None, "", "Fierce sage warrior Bhagwan Parashurama holding glowing Parashu battleaxe storming into Mithila hall"),
                    (2, "Parashurama Fury", 12.0, False, "", "भगवान परशुराम", "किस दुष्ट ने मेरे गुरु शिवजी का महाधनुष तोड़ा है? आज वह मेरा काल बनेगा!", "Close-up talking head of furious bearded Parashurama shouting angrily in royal hall"),
                    (3, "Lakshmana Witty Reply", 12.0, False, "", "वीर लक्ष्मण", "मुनिवर! बचपन में हमने बहुत धनुष तोड़े—इस पुराने धनुष पर इतना क्रोध क्यों?", "Calm smiling young Lakshmana talking head speaking fearlessly"),
                    (4, "Rama Humble Intervention", 15.0, False, "", "प्रभु श्री राम", "हे मुनिश्रेष्ठ! शिवधनुष तोड़ने वाला आपका ही कोई दास होगा—कृपया लक्ष्मण को क्षमा करें!", "Serene humble Shri Rama in royal Surya-vamsha Kirita Mukuta crown speaking gently with folded hands"),
                    (5, "Parashurama Realization", 15.0, False, "", "भगवान परशुराम", "क्षमा प्रभु! आप साक्षात नारायण हैं—मेरा संदेह आज सदा के लिए मिट गया!", "Reverent Parashurama bowing respectfully before glowing Shri Rama"),
                    (6, "Vivah Hook", 12.0, True, "अब जनकपुरी में कौन-सा दिव्य विवाहोत्सव रचा जाएगा? जानिए भाग 3 में!", None, "", "Festive Mithila palace lamps and temple Shankh conch resonance")
                ],
                [{"speaker": "भगवान परशुराम", "line": "किसने शिवजी का महाधनुष तोड़ा?"}, {"speaker": "प्रभु श्री राम", "line": "वह आपका ही कोई दास होगा मुनिश्रेष्ठ!"}],
            )
        elif "विवाह" in topic_title and "सीता" in topic_title:
            return cls._build_omni_episode(
                "राजा जनक के निमंत्रण पर महाराज दशरथ भव्य बारात लेकर जनकपुरी पधारे!",
                "पावन अग्नि के समक्ष माता सीता और प्रभु श्री राम का दिव्य पाणिग्रहण संपन्न हुआ।",
                "मिथिला की भावुक विदाई के बाद पूरी अयोध्या दीपों से जगमगा उठी।",
                "पर राज्याभिषेक से ठीक पहले ही महल में कौन-सा महाषड्यंत्र रचा जाने वाला था?",
                "जानिए अगले भाग में! @itihasasaga को अभी फॉलो करें!",
                [
                    (1, "Barat Arrives", 12.0, True, "राजा जनक के निमंत्रण पर महाराज दशरथ भव्य बारात लेकर जनकपुरी पधारे!", None, "", "Festive royal procession reaching illuminated Mithila palace gates with trumpets"),
                    (2, "Mandap Blessing", 12.0, True, "महर्षि वशिष्ठ और विश्वामित्र के मंत्रों से विवाह मंडप गुंजायमान हो उठा।", None, "", "Sacred Vedic wedding fire mandap glowing in golden flowers"),
                    (3, "Sacred Vows", 15.0, False, "", "प्रभु श्री राम", "हे सीते! आज पावन अग्नि के समक्ष मैं जीवनभर साथ और मर्यादा का वचन देता हूँ।", "Talking head of serene Shri Rama in golden Surya-vamsha Kirita Mukuta crown speaking gently before sacred fire"),
                    (4, "Sita Consent", 15.0, False, "", "माता सीता", "हे स्वामी! आपके चरणों के साथ धर्म पथ पर चलना ही मेरा परम सौभाग्य है।", "Graceful talking head of Mata Sita in crimson-gold Banarasi bridal silk smiling serenely"),
                    (5, "Emotional Bidai", 12.0, True, "मिथिला की भावुक विदाई के बाद पूरी अयोध्या दीपों और मंगलगीतों से जगमगा उठी!", None, "", "Ayodhya illuminated with thousands of diyas welcoming Shri Rama and Mata Sita"),
                    (6, "Exile Conspiracy Hook", 12.0, True, "पर राज्याभिषेक से पहले ही कौन-सा षड्यंत्र रचा जाने वाला था? जानिए भाग 4 में!", None, "", "Flickering lamp shadow inside palace corridor with temple Shankh resonance")
                ],
                [{"speaker": "प्रभु श्री राम", "line": "मैं जीवनभर मर्यादा का वचन देता हूँ।"}],
            )
        elif "धनुर्भंग" in topic_title or "पिनाक" in topic_title or ("धनुष" in topic_title and "टूटा" in topic_title):
            opening_hook = "सोचिए! राजा जनक की भरी सभा में जब त्रैलोक्य-विजयी महारथियों का अहंकार धूल में मिल चुका था! आठ पहियों वाले लोहे के संदूक में रखा महादेव पिनाक का वह महाधनुष जिसे पांच हजार बलशाली वीर भी नहीं हिला पाए!"
            narrative_body = "सभा में छा गया था गहरा सन्नाटा! राजा जनक विलाप कर उठे क्या यह पृथ्वी वीरों से शून्य हो गई? तभी महर्षि विश्वामित्र का सिंहनाद गूंजा—उत्तिष्ठ राम! उठो वत्स, और इस धनुष पर प्रत्यंचा चढ़ाओ!"
            climax = "आगे बढ़े मर्यादा पुरुषोत्तम प्रभु श्री राम, मुख पर वही शांत अलौकिक मुस्कान! एक ही हाथ से उस महाधनुष को पुष्प की भांति उठाया, कान तक प्रत्यंचा खींची और तड़ाक की प्रलयंकारी गर्जना के साथ धनुष बीच से टूट गया!"
            resolution = "कांप उठे तीनों लोक! जनकपुरी में जय-जयकार गूंज उठी और माता सीता ने मंद मुस्कान के साथ श्री राम के गले में वरमाला डाल दी!"
            conclusion = "यह शक्ति का नहीं बल्कि मर्यादा और समर्पण का महाविजयघोष था! अगला भाग: जनकपुरी में आनंदोत्सव और दिव्य विवाह! इतिहास सागा को अभी फॉलो करें!"
            dialogue = [
                {"speaker": "महर्षि विश्वामित्र", "line": "उत्तिष्ठ राम! पूरय धनुः!"},
                {"speaker": "मर्यादा पुरुषोत्तम प्रभु श्री राम", "line": "गुरुदेव की आज्ञा ही मेरा परम धर्म है।"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "Opening Dramatic Hook", "duration_sec": 13.0, "narrator_text_hindi": opening_hook, "visual_description_english": "Ancient Mithila royal court, 5000 warriors failing to move the massive 8-wheeled Pinaka bow of Lord Shiva"},
                {"scene_index": 2, "scene_name": "Crisis & Vishvamitra Command", "duration_sec": 14.0, "narrator_text_hindi": narrative_body, "visual_description_english": "King Janaka weeping in sorrow on the royal throne as Sage Vishvamitra commands Prince Rama"},
                {"scene_index": 3, "scene_name": "Heroic Intervention & Climax", "duration_sec": 16.0, "narrator_text_hindi": climax, "dialogue_speaker": "मर्यादा पुरुषोत्तम प्रभु श्री राम", "dialogue_hindi": "गुरुदेव की आज्ञा ही मेरा परम धर्म है।", "visual_description_english": "Lord Rama in royal Surya-vamsha Kirita Mukuta golden crown with rubies effortlessly lifting the Pinaka bow as divine lightning flashes"},
                {"scene_index": 4, "scene_name": "Divine Revelation & Garland", "duration_sec": 14.0, "narrator_text_hindi": resolution, "visual_description_english": "Mata Sita in divine red silk putting the celestial flower garland around Lord Rama's neck as flower petals rain down"},
                {"scene_index": 5, "scene_name": "Dharmic Outro & Shankh", "duration_sec": 13.0, "narrator_text_hindi": conclusion, "visual_description_english": "Sacred Shankh conch sounding over ancient Bharatvarsha with divine golden aura and temple spires"}
            ]
            duration = 70.0
        elif "नीलकंठ" in topic_title or "शिव" in topic_title or "विष" in topic_title:
            opening_hook = "जब क्षीरसागर के महामंथन से अमृत नहीं, बल्कि सम्पूर्ण ब्रह्मांड को भस्म करने वाला कालकूट विष निकला—तो देव और दानव दोनों भय से कांप उठे!"
            narrative_body = "उस भयानक विष की ज्वाला से सूर्य का तेज भी धुंधला पड़ने लगा। कोई देव, कोई असुर उस विष को छूने का साहस नहीं जुटा सका। तब समस्त सृष्टि की रक्षा के लिए तीनों लोकों की दृष्टि केवल कैलाश की ओर उठी।"
            climax = "भगवान शिव ने मुस्कुराकर उस प्रलयंकारी विष को अपनी हथेली में समेटा और एक ही घूंट में पी लिया! माता पार्वती ने तुरंत उनके कंठ को स्पर्श किया, ताकि कालकूट विष सृष्टि के उदर में न जा सके!"
            resolution = "विष वहीं महादेव के कंठ में ठहर गया और उनका कंठ नीला पड़ गया। उसी क्षण से देवाधिदेव महादेव संसार में 'नीलकंठ' कहलाए, जिन्होंने सृष्टि के प्राणों की रक्षा की!"
            conclusion = "यह त्याग सिखाता है कि जो संसार के विष को पीकर भी शांत रहे, वही देवों के देव महादेव हैं! इतिहास सागा को अभी फॉलो करें!"
            dialogue = [
                {"speaker": "देवगण", "line": "त्राहिमाम महादेव! इस हलाहल की ज्वाला से तीनों लोकों को बचाइए!"},
                {"speaker": "महादेव शिव", "line": "संसार की रक्षा के लिए यदि विषपान भी करना पड़े, तो यही मेरा धर्म है।"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "Ocean Churning Crisis", "duration_sec": 13.0, "narrator_text_hindi": opening_hook, "visual_description_english": "Cosmic ocean churning with deadly dark purple Kalakuta poison engulfing the heavens"},
                {"scene_index": 2, "scene_name": "Gods Pleading at Kailash", "duration_sec": 14.0, "narrator_text_hindi": narrative_body, "visual_description_english": "Devas and Asuras trembling with folded hands before Lord Shiva on Mount Kailash"},
                {"scene_index": 3, "scene_name": "Lord Shiva Consumes Poison", "duration_sec": 16.0, "narrator_text_hindi": climax, "dialogue_speaker": "महादेव शिव", "dialogue_hindi": "संसार की रक्षा के लिए यदि विषपान भी करना पड़े, तो यही मेरा धर्म है।", "visual_description_english": "Lord Shiva calmly drinking the fiery dark poison as Goddess Parvati places her divine hand on his throat"},
                {"scene_index": 4, "scene_name": "Blue Throat Revelation (Neelkantha)", "duration_sec": 14.0, "narrator_text_hindi": resolution, "visual_description_english": "Lord Shiva's throat glowing radiant sapphire blue with a divine crescent moon aura"},
                {"scene_index": 5, "scene_name": "Dharmic Outro & Shankh", "duration_sec": 13.0, "narrator_text_hindi": conclusion, "visual_description_english": "Mount Kailash glowing in divine cosmic light with Om sound and sacred Himalayan tranquility"}
            ]
            duration = 70.0
        elif "भीष्म" in topic_title or "शांतनु" in topic_title or "गंगा" in topic_title:
            opening_hook = "कुरुवंश का वह प्रलयंकारी दिन, जब युवराज देवव्रत ने अपने पिता राजा शांतनु के मौन विलाप और त्याग को देखकर इतिहास की सबसे कठिन प्रतिज्ञा ली!"
            narrative_body = "निषादराज सत्यवती का विवाह शांतनु से कराने को तैयार नहीं थे, क्योंकि उन्हें डर था कि देवव्रत के होते हुए सत्यवती की संतान कभी हस्तिनापुर के सिंहासन पर नहीं बैठ पाएगी!"
            climax = "तब युवराज देवव्रत आगे बढ़े और दोनों हाथ उठाकर गंगा तट पर गूंजती आवाज में बोले—'आज से मैं हस्तिनापुर के राजसिंहासन का त्याग करता हूँ और आजीवन अखंड ब्रह्मचर्य का पालन करूँगा!'"
            resolution = "आकाश से देवताओं ने पुष्प वर्षा की और स्वर्ग से ध्वनि गूंजी—'भीष्म! भीष्म!' उस दिन से देवव्रत संसार में 'भीष्म' कहलाए, जिन्होंने पिता के सुख के लिए अपना सब कुछ न्योछावर कर दिया!"
            conclusion = "यह त्याग संसार के इतिहास में अमर हो गया! अगला भाग: हस्तिनापुर की रंगभूमि में महारथी कर्ण का प्राकट्य! इतिहास सागा को अभी फॉलो करें!"
            dialogue = [
                {"speaker": "देवव्रत भीष्म", "line": "मैं हस्तिनापुर के राज्य और विवाह दोनों का आजीवन त्याग करता हूँ!"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "The King's Grief", "duration_sec": 13.0, "narrator_text_hindi": opening_hook, "visual_description_english": "King Shantanu weeping silently in Hastinapur palace as Prince Devavrata watches with filial devotion"},
                {"scene_index": 2, "scene_name": "The Impossible Demand", "duration_sec": 14.0, "narrator_text_hindi": narrative_body, "visual_description_english": "Nishadraj sternly refusing King Shantanu's marriage proposal unless Devavrata renounces the throne"},
                {"scene_index": 3, "scene_name": "The Terrible Vow (Bhishma Pratigya)", "duration_sec": 16.0, "narrator_text_hindi": climax, "dialogue_speaker": "देवव्रत भीष्म", "dialogue_hindi": "मैं हस्तिनापुर के राज्य और विवाह दोनों का आजीवन त्याग करता हूँ!", "visual_description_english": "Young heroic warrior Prince Devavrata raising his right hand in sacred vow on the holy river Ganga bank"},
                {"scene_index": 4, "scene_name": "Celestial Applause", "duration_sec": 14.0, "narrator_text_hindi": resolution, "visual_description_english": "Celestial devas raining fragrant golden flowers from the clouds as golden thunder announces the title Bhishma"},
                {"scene_index": 5, "scene_name": "Dharmic Outro & Shankh", "duration_sec": 13.0, "narrator_text_hindi": conclusion, "visual_description_english": "Sacred conch sounding across the royal battlements of ancient Hastinapur at sunset"}
            ]
            duration = 70.0
        elif "घटोत्कच" in topic_title:
            opening_hook = "कुरुक्षेत्र की वह 14वीं रात, जब घटोत्कच ने अपनी माया से कौरव सेना में ऐसा भीषण हाहाकार मचाया कि दुर्योधन भय से कांप उठा!"
            narrative_body = "आकाश से अंगारों की वर्षा हो रही थी और कौरव सेना तिनके की तरह बिखर रही थी। दुर्योधन भागता हुआ कर्ण के चरणों में गिरा—'कर्ण! अपनी अमोघ शक्ति चलाओ, वर्ना आज कौरव वंश का अंत निश्चित है!'"
            climax = "कर्ण ने अर्जुन के वध के लिए इंद्रदेव से प्राप्त 'वासव शक्ति' को निकाला और घटोत्कच पर छोड़ दिया! बाण घटोत्कच के सीने में लगा, पर गिरते हुए भी उस वीर ने कौरवों की एक पूरी अक्षौहिणी सेना को कुचल दिया!"
            resolution = "घटोत्कच ने वीरगति पाई, परंतु उसने अर्जुन के प्राणों की रक्षा कर पांडवों की अंतिम विजय सुनिश्चित कर दी। भगवान श्री कृष्ण मुस्कुराए, क्योंकि धर्म का पलड़ा भारी हो चुका था!"
            conclusion = "यह बलिदान मित्रता और राष्ट्रधर्म की पराकाष्ठा थी! अगला भाग: महाभारत का निर्णायक युद्ध! इतिहास सागा को अभी फॉलो करें!"
            dialogue = [
                {"speaker": "दुर्योधन", "line": "कर्ण! अपनी अमोघ शक्ति चलाओ, वर्ना कौरव वंश का सूर्य आज ही अस्त हो जाएगा!"}
            ]
            scenes = [
                {"scene_index": 1, "scene_name": "Midnight Battle Hook", "duration_sec": 13.0, "narrator_text_hindi": opening_hook, "visual_description_english": "Kurukshetra night battle with Ghatotkacha using cosmic illusion and colossal scale"},
                {"scene_index": 2, "scene_name": "Duryodhana Panic", "duration_sec": 14.0, "narrator_text_hindi": narrative_body, "visual_description_english": "Duryodhana in panic pleading with warrior Karna amidst battlefield fire"},
                {"scene_index": 3, "scene_name": "Vasava Shakti Release", "duration_sec": 16.0, "narrator_text_hindi": climax, "dialogue_speaker": "दुर्योधन", "dialogue_hindi": "कर्ण! अपनी अमोघ शक्ति चलाओ!", "visual_description_english": "Karna unleashing the glowing divine Vasava Shakti spear of Indra lighting up the midnight sky"},
                {"scene_index": 4, "scene_name": "Ghatotkacha Sacrifice", "duration_sec": 14.0, "narrator_text_hindi": resolution, "visual_description_english": "Giant heroic warrior Ghatotkacha falling with smile as Lord Krishna nods in divine knowing"},
                {"scene_index": 5, "scene_name": "Dharmic Outro", "duration_sec": 13.0, "narrator_text_hindi": conclusion, "visual_description_english": "Sacred Shankh sounding across Kurukshetra dawn with chariot flags fluttering"}
            ]
            duration = 70.0
        else:
            return cls._build_omni_fallback_for_unknown(topic_title, canonical_source)

        full_screenplay = (
            f"[दृश्य १ - तीव्र हुक (0-13s)] {opening_hook}\n\n"
            f"[दृश्य २ - कथा विस्तार (13-27s)] {narrative_body}\n\n"
            f"[दृश्य ३ - चरमोत्कर्ष / क्लाइमेक्स (27-43s)] {climax}\n\n"
            f"[दृश्य ४ - दिव्य परिणाम (43-57s)] {resolution}\n\n"
            f"[दृश्य ५ - दार्शनिक समापन (57-70s)] {conclusion}"
        )

        return {
            "id": f"script_{uuid.uuid4().hex[:10]}",
            "format": "SHORT",
            "opening_hook_hindi": opening_hook,
            "narrative_body_hindi": narrative_body,
            "climax_hindi": climax,
            "resolution_hindi": resolution,
            "conclusion_hindi": conclusion,
            "dialogue_excerpts": dialogue,
            "full_screenplay_devanagari": full_screenplay,
            "estimated_duration_sec": duration,
            "scenes": scenes,
        }

    @classmethod
    def _build_omni_episode(
        cls,
        opening_hook: str,
        narrative_body: str,
        climax: str,
        resolution: str,
        conclusion: str,
        scene_tuples: List[tuple],
        dialogue: List[Dict[str, str]],
    ) -> Dict[str, Any]:
        scenes = []
        screenplay_parts = []
        cursor = 0
        for idx, name, dur, is_narr, narr, spk, dial, vis in scene_tuples:
            scenes.append({
                "scene_index": idx,
                "scene_name": name,
                "duration_sec": float(dur),
                "render_mode": "vertex_omni_t2v",
                "is_pure_narrator": bool(is_narr),
                "narrator_text_hindi": narr,
                "dialogue_speaker": spk,
                "dialogue_hindi": dial,
                "visual_description_english": vis,
            })
            spoken = narr or f"{spk}: {dial}" if spk else dial
            screenplay_parts.append(f"[दृश्य {idx} ({cursor}-{int(cursor + dur)}s)] {spoken}")
            cursor += int(dur)
        return {
            "id": f"script_{uuid.uuid4().hex[:10]}",
            "format": "SHORT",
            "opening_hook_hindi": opening_hook,
            "narrative_body_hindi": narrative_body,
            "climax_hindi": climax,
            "resolution_hindi": resolution,
            "conclusion_hindi": conclusion,
            "dialogue_excerpts": dialogue,
            "full_screenplay_devanagari": "\n\n".join(screenplay_parts),
            "estimated_duration_sec": float(sum(s["duration_sec"] for s in scenes)),
            "scenes": scenes,
        }

    @classmethod
    def _build_omni_fallback_for_unknown(cls, topic_title: str, canonical_source: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        def _cap_words(text: str, max_words: int = 20) -> str:
            words = (text or "").strip().split()
            return " ".join(words[:max_words])

        summary = (canonical_source or {}).get("canonical_summary_hindi", "").strip()
        epic_name = (canonical_source or {}).get("epic_name", "सनातन धर्म ग्रंथ")
        opening_hook = _cap_words(f"सनातन इतिहास का अविस्मरणीय प्रसंग: {topic_title}", 18)
        narrative_body = _cap_words(summary or f"यह दिव्य कथा {epic_name} के प्रामाणिक ग्रंथ से ली गई है!", 20)
        climax = "धर्म, सत्य और मर्यादा के इस संघर्ष ने संपूर्ण आर्यावर्त को नया मार्ग दिखाया!"
        resolution = "जब-जब अधर्म बढ़ा, तब-तब सत्य और भक्ति की विजय ने तीनों लोकों को आलोकित किया!"
        conclusion = "सनातन इतिहास के ऐसे ही प्रामाणिक प्रसंग देखने के लिए @itihasasaga को अभी फॉलो करें!"
        ep = cls._build_omni_episode(
            opening_hook, narrative_body, climax, resolution, conclusion,
            [
                (1, "Topic Premise", 12.0, True, opening_hook, None, "", f"Cinematic 9:16 photorealistic ancient Bharatvarsha temple palace depicting {topic_title}"),
                (2, "Scriptural Context", 12.0, True, narrative_body, None, "", "Warm golden sunrise over ancient sacred Vedic court with glowing oil lamps"),
                (3, "Dramatic Escalation", 12.0, True, climax, None, "", "Intense heroic tension among classical Indian warriors and sages in traditional Vedic robes"),
                (4, "Divine Resolution", 12.0, True, resolution, None, "", "Celestial golden rays parting dark clouds over serene ancient riverbank"),
                (5, "Outro & Subscribe", 12.0, True, conclusion, None, "", "Sacred temple bells and resonant Shankh conch over ancient Bharatvarsha"),
            ],
            [],
        )
        ep["is_generic_fallback"] = True
        return ep

    @classmethod
    def generate_longform_script(cls, topic_data: Dict[str, Any], canonical_source: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates a genuine 8-15 minute (1,300+ Hindi words, 10-chapter) long-form screenplay
        grounded in canonical scriptures so natural Hindi TTS reaches 8-12+ minutes.
        """
        topic_title = topic_data.get("title_hindi", "")

        if "भीष्म" in topic_title or "महाभारत" in topic_title or "युधिष्ठिर" in topic_title:
            chapters = [
                {
                    "scene_name": "अंक १: कुरुक्षेत्र का सन्नाटा और युधिष्ठिर का पश्चाताप",
                    "narration_hindi": (
                        "जब कुरुक्षेत्र की रक्त-रंजित भूमि पर अठारह दिनों का महासंग्राम समाप्त हुआ, तो पांडवों के शिविर में विजय का उल्लास नहीं, बल्कि एक गहरा और भारी सन्नाटा पसरा था। "
                        "हस्तिनापुर का सिंहासन अब धर्मराज युधिष्ठिर के चरणों में था, किंतु उनके हृदय में राज्य का सुख नहीं, अपार शोक और ग्लानि की अग्नि धधक रही थी। "
                        "उन्होंने अपने पूज्य गुरु द्रोणाचार्य, अपने ज्येष्ठ भ्राता कर्ण, अपने वीर पुत्रों और लाखों निर्दोष योद्धाओं के शव इस धर्मक्षेत्र में बिखरे देखे थे। "
                        "युधिष्ठिर बार-बार यही सोच रहे थे कि यदि इस सिंहासन का मूल्य इतने परिजनों का रक्त है, तो ऐसे राज्य को भोगने से श्रेष्ठ है वन में जाकर तपस्या करना। "
                        "अर्जुन, भीम, नकुल, सहदेव और द्रौपदी ने उन्हें बहुत समझाया, पर धर्मराज के मन का यह महाद्वंद्व शांत होने का नाम नहीं ले रहा था।"
                    ),
                    "camera_movement": "Slow sweeping panoramic crane shot across Kurukshetra at dusk",
                    "lighting": "Smoky twilight amber embers, melancholic golden haze",
                    "visual_prompt": "Cinematic 16:9 widescreen, epic historical battlefield of Kurukshetra at twilight after war, broken chariots, tattered banners, melancholic golden mist, Yudhishthira standing in quiet grief, ultra-realistic 8k 3D film render"
                },
                {
                    "scene_name": "अंक २: श्री कृष्ण का मार्गदर्शन और शरशैया की ओर प्रस्थान",
                    "narration_hindi": (
                        "जब समस्त भाइयों और ऋषियों के तर्क युधिष्ठिर के भीतर के संताप को दूर नहीं कर सके, तब भगवान श्री कृष्ण ने शांत स्वर में एक अद्भुत मार्ग सुझाया। "
                        "श्री कृष्ण ने कहा कि हे धर्मराज, यदि तुम्हारे भीतर राजधर्म, न्याय, कर्तव्य और मोक्ष के विषय में कोई भी संदेह शेष है, तो पृथ्वी पर इस समय केवल एक ही महापुरुष हैं जो तुम्हारे हर प्रश्न का उत्तर दे सकते हैं। "
                        "वे हैं कुरुवंश के महान पितामह भीष्म, जो सूर्य के उत्तरायण होने की प्रतीक्षा में कुरुक्षेत्र की पावन भूमि पर बाणों की शैया पर लेटे हुए हैं। "
                        "श्री कृष्ण ने चेतावनी दी कि जब पितामह भीष्म इस संसार से विदा हो जाएंगे, तो उनके साथ ही प्राचीन वेदज्ञान, नीतिशास्त्र और राजधर्म का एक पूरा युग भी अस्त हो जाएगा। "
                        "इसलिए विलंब किए बिना हमें उनकी शरण में जाकर उस अमूल्य ज्ञान को संपूर्ण मानवता के लिए सुरक्षित कर लेना चाहिए।"
                    ),
                    "camera_movement": "Tracking medium shot following Krishna and the Pandavas walking across the sacred plains",
                    "lighting": "Ethereal golden aura emanating around Krishna against twilight sky",
                    "visual_prompt": "Cinematic 16:9, Lord Krishna guiding Yudhishthira and Pandavas across twilight Kurukshetra plains toward Bhishma, dignified solemnity, golden rim lighting, 3D animated film quality"
                },
                {
                    "scene_name": "अंक ३: शरशैया पर पितामह भीष्म का अलौकिक दर्शन",
                    "narration_hindi": (
                        "जब श्री कृष्ण और पांचों पांडव उस स्थान पर पहुंचे, तो वहां का दृश्य देखकर हर हृदय श्रद्धा और करुणा से भर उठा। "
                        "अर्जुन के तीक्ष्ण बाणों से निर्मित शैया पर पितामह भीष्म ऐसे विराजमान थे मानो स्वयं देवगुरु बृहस्पति अथवा तपस्वी वशिष्ठ ध्यानमग्न हों। "
                        "उनका संपूर्ण शरीर बाणों से बिंधा हुआ था, परंतु उनके मुखमंडल पर न कोई पीड़ा थी, न कोई क्रोध, और न ही मृत्यु का तनिक भी भय। "
                        "आसपास महर्षि व्यास, देवर्षि नारद, धौम्य ऋषि और अनेक तपस्वी मौन होकर उस महायोद्धा के अंतिम दर्शन के लिए एकत्र थे। "
                        "श्री कृष्ण ने अपनी योगमाया से पितामह भीष्म की शारीरिक पीड़ा को शांत कर दिया और उन्हें दिव्य स्मृति तथा अखंड तेज प्रदान किया, जिससे वे युधिष्ठिर को राजधर्म का महान उपदेश दे सकें।"
                    ),
                    "camera_movement": "Slow reverent push-in toward Grandfather Bhishma on the bed of arrows",
                    "lighting": "Celestial sun rays piercing through dark clouds onto Bhishma's serene face",
                    "visual_prompt": "Cinematic 16:9, Grandfather Bhishma resting serenely on a bed of arrows, white beard, calm yogic radiance, surrounded by Vyasa, Narada, Krishna and Pandavas bowing in reverence, dramatic volumetric sunlight"
                },
                {
                    "scene_name": "अंक ४: युधिष्ठिर का प्रथम प्रश्न — राजा का सर्वोच्च धर्म क्या है",
                    "narration_hindi": (
                        "युधिष्ठिर हाथ जोड़कर पितामह भीष्म के चरणों में नतमस्तक हुए और कांपते स्वर में बोले कि हे पितामह, मेरे कारण इस धरती पर इतना भीषण संहार हुआ है। "
                        "मैं किस नैतिक अधिकार से इस रक्त से सने सिंहासन पर बैठूं, और एक राजा का सर्वोच्च धर्म वास्तव में क्या होता है? "
                        "पितामह भीष्म ने स्नेहपूर्ण दृष्टि से युधिष्ठिर की ओर देखा और कहा कि हे कुंतीपुत्र, शोक करना मनुष्य का स्वभाव है, किंतु कर्तव्य से विमुख होना क्षत्रिय और शासक का अधर्म है। "
                        "राजा का पद किसी व्यक्ति के निजी सुख या भोग के लिए नहीं होता, बल्कि वह संपूर्ण प्रजा की रक्षा, न्याय और व्यवस्था का सबसे कठिन तप है। "
                        "जैसे गर्भवती माता अपनी रुचि को त्यागकर सदैव गर्भस्थ शिशु के हित का चिंतन करती है, वैसे ही आदर्श राजा को अपने व्यक्तिगत सुख को भूलकर केवल प्रजा के कल्याण का विचार करना चाहिए।"
                    ),
                    "camera_movement": "Intimate two-shot shifting from kneeling Yudhishthira to Bhishma speaking",
                    "lighting": "Warm sacred firelight mixed with soft golden dawn light",
                    "visual_prompt": "Cinematic 16:9, Yudhishthira kneeling with folded hands before Bhishma on bed of arrows, solemn emotional dialogue, ancient Vedic sages listening in background, rich golden film cinematography"
                },
                {
                    "scene_name": "अंक ५: राजधर्म, दंडनीति और न्याय का संतुलन",
                    "narration_hindi": (
                        "पितामह भीष्म ने शांति पर्व में शासन व्यवस्था के उन गहन सिद्धांतों को स्पष्ट किया जो आज भी लोककल्याणकारी राज्य के आधार स्तंभ माने जाते हैं। "
                        "उन्होंने कहा कि यदि राज्य में दंडनीति दुर्बल पड़ जाए, तो बलवान लोग निर्बलों का भक्षण करने लगते हैं, जिसे शास्त्रों में मत्स्यन्याय कहा गया है। "
                        "किंतु यदि राजा बिना विवेक के कठोर और क्रूर दंड दे, तो प्रजा भयभीत होकर अपने ही शासक के विरुद्ध हो जाती है। "
                        "इसलिए राजा को कर वसूलते समय भी उस मधुमक्खी की भांति आचरण करना चाहिए, जो फूल को बिना क्षति पहुंचाए केवल उतना ही मधुर रस ग्रहण करती है जितना आवश्यक है। "
                        "जो शासक अनाथों, वृद्धों, निर्धनों और सत्यवादी नागरिकों की रक्षा करता है, उसी का राज्य युगों तक स्थिर और समृद्ध बना रहता है।"
                    ),
                    "camera_movement": "Visual montage transitioning from Bhishma to ancient prosperous Hastinapura court",
                    "lighting": "Regal warm gold and saffron ambient illumination",
                    "visual_prompt": "Cinematic 16:9, grand ancient Indian royal court of Hastinapura showing fair justice, balanced scales of dharma, prosperous citizens and wise ministers, majestic warm sunlight, 3D animated epic"
                },
                {
                    "scene_name": "अंक ६: धर्म की सूक्ष्मता और आपद्धर्म का रहस्य",
                    "narration_hindi": (
                        "आगे बढ़ते हुए युधिष्ठिर ने एक अत्यंत जटिल प्रश्न पूछा कि जब दो कर्तव्य आपस में टकरा जाएं, तो मनुष्य कैसे जाने कि सच्चा धर्म क्या है? "
                        "पितामह भीष्म ने गंभीर स्वर में कहा कि हे युधिष्ठिर, धर्म कोई जड़ और कठोर पत्थर नहीं है जो हर परिस्थिति में एक जैसा दिखे; धर्म की गति अत्यंत सूक्ष्म होती है। "
                        "सामान्य काल में सत्य बोलना परम धर्म है, परंतु यदि किसी निर्दोष प्राणी के प्राण संकट में हों, तो केवल शब्दों की तकनीकी शुद्धता से बड़ा धर्म उस निर्दोष की रक्षा करना है। "
                        "अहिंसा, सत्य, अक्रोध, दया और संयम—ये पांच गुण हर युग में धर्म की कसौटी हैं। "
                        "जब भी मन दुविधा में पड़े, तब केवल एक सूत्र का स्मरण करना चाहिए कि जो व्यवहार हमें अपने लिए अप्रिय लगता है, वैसा व्यवहार हमें दूसरों के प्रति कभी नहीं करना चाहिए।"
                    ),
                    "camera_movement": "Slow orbital camera revolving gently around Bhishma and listening Pandavas",
                    "lighting": "Soft luminous morning rays highlighting dust motes in the sacred air",
                    "visual_prompt": "Cinematic 16:9, close-up of wise Grandfather Bhishma imparting profound philosophy, Pandavas and Krishna deeply absorbed, serene golden morning atmosphere, ultra-detailed 3D animation"
                },
                {
                    "scene_name": "अंक ७: कुरुसभा का मौन — द्रौपदी के प्रश्न पर भीष्म की स्वीकारोक्ति",
                    "narration_hindi": (
                        "जब पितामह भीष्म धर्म की सूक्ष्म व्याख्या कर रहे थे, तभी वहां उपस्थित पांचाली द्रौपदी से रहा न गया और उनके नेत्रों में अतीत की वेदना उतर आई। "
                        "द्रौपदी ने शांत किंतु मर्मभेदी प्रश्न किया कि हे पितामह, आज आपके मुख से धर्म का इतना पवित्र ज्ञान सुनकर मन व्याकुल हो उठा है—जब भरी कुरुसभा में मेरा अपमान हो रहा था, तब यह धर्मज्ञान कहां चला गया था? "
                        "यह सुनकर संपूर्ण सभा स्तब्ध रह गई और पितामह भीष्म के नेत्रों से अश्रु की धारा बह निकली। "
                        "उन्होंने बिना किसी संकोच या अहंकार के स्वीकार किया कि हे पुत्री, उस दिन मैंने दुर्योधन का अन्न खाया था और राज्य के प्रति अपनी व्यक्तिगत प्रतिज्ञा को सर्वोच्च मान लिया था। "
                        "अन्याय होते देखकर भी मौन रह जाना मेरा सबसे बड़ा अपराध था, और आज अर्जुन के बाणों ने मेरे उस दूषित रक्त को शुद्ध करके मुझे मेरे दोष का प्रायश्चित कराया है।"
                    ),
                    "camera_movement": "Dramatic slow zoom onto Draupadi's tearful resolute gaze then cutting to Bhishma's weeping eyes",
                    "lighting": "High-contrast amber rim light with deep dramatic shadows",
                    "visual_prompt": "Cinematic 16:9, Draupadi asking a poignant question with dignified tears, Grandfather Bhishma bowing his head in solemn remorse on the bed of arrows, intense emotional cinematic lighting"
                },
                {
                    "scene_name": "अंक ८: मोक्षधर्म और क्रोध तथा लोभ पर विजय",
                    "narration_hindi": (
                        "इसके पश्चात पितामह भीष्म ने युधिष्ठिर को मोक्षधर्म का वह दिव्य उपदेश दिया जो मनुष्य को केवल श्रेष्ठ राजा ही नहीं, बल्कि एक मुक्त आत्मा भी बनाता है। "
                        "उन्होंने बताया कि मनुष्य का सबसे बड़ा शत्रु बाहर की कोई सेना नहीं, बल्कि उसके भीतर बैठा लोभ, अहंकार और अनियंत्रित क्रोध है। "
                        "जिस प्रकार ईंधन डालने से अग्नि कभी तृप्त नहीं होती, उसी प्रकार केवल भोग और संपत्ति के संग्रह से मनुष्य की तृष्णा कभी शांत नहीं हो सकती। "
                        "जो व्यक्ति सुख और दुख, लाभ और हानि, तथा मान और अपमान में अपने चित्त को सम बनाए रखता है, वही वास्तव में विजयी और स्वाधीन है। "
                        "पितामह ने कहा कि सच्चा त्याग संसार से भाग जाना नहीं है, बल्कि संसार के मध्य रहकर भी स्वार्थ और आसक्ति का त्याग करते हुए निष्काम कर्म करना है।"
                    ),
                    "camera_movement": "Smooth rising crane shot over the tranquil meditation circle",
                    "lighting": "Pure radiant morning sunlight symbolizing inner awakening",
                    "visual_prompt": "Cinematic 16:9, cosmic visualization blending Bhishma's discourse with serene Himalayan sunrise and tranquil lotus pond metaphor, spiritual golden light, 8k 3D mythological art"
                },
                {
                    "scene_name": "अंक ९: विष्णु सहस्रनाम और उत्तरायण का पावन क्षण",
                    "narration_hindi": (
                        "अपने अंतिम संवाद में युधिष्ठिर ने पितामह से पूछा कि इस संपूर्ण ब्रह्मांड में वह कौन सा एक परम तत्व है जिसका स्मरण करने से मनुष्य समस्त दुखों से पार हो जाता है? "
                        "तब पितामह भीष्म ने सामने विराजमान भगवान श्री कृष्ण की ओर संकेत किया और उस अमर स्तोत्र का उच्चारण किया जिसे आज संपूर्ण विश्व विष्णु सहस्रनाम के रूप में जानता है। "
                        "अट्ठावन दिनों तक शरशैया पर प्रतीक्षा करने के बाद, जब माघ शुक्ल अष्टमी को सूर्य ने उत्तरायण की पावन यात्रा आरंभ की, तब पितामह ने सबको अंतिम प्रणाम किया। "
                        "उन्होंने श्री कृष्ण से विनम्र प्रार्थना की कि हे देवकी नंदन, अब मुझे अपने इस नश्वर शरीर को त्यागने की अनुमति प्रदान करें। "
                        "श्री कृष्ण के मुस्कुराकर स्वीकृति देते ही पितामह भीष्म ने योगबल से अपने प्राणों को ब्रह्मरंध्र में स्थिर किया और आकाश की ओर प्रयाण कर गए।"
                    ),
                    "camera_movement": "Slow ascending vertical camera movement following golden celestial light into the heavens",
                    "lighting": "Blinding divine white and golden aura illuminating the morning sky",
                    "visual_prompt": "Cinematic 16:9, sacred dawn of Uttarayana, golden sun rising over Kurukshetra, ethereal divine light ascending from Bhishma toward celestial skies with showers of heavenly flowers"
                },
                {
                    "scene_name": "अंक १०: शांति पर्व का शाश्वत संदेश",
                    "narration_hindi": (
                        "पितामह भीष्म के महाप्रयाण के साथ ही महाभारत का एक महान युग समाप्त हुआ, किंतु उनके वचन आज भी सहस्राब्दियों के पार हमारा मार्गदर्शन कर रहे हैं। "
                        "युधिष्ठिर ने पितामह के प्रत्येक उपदेश को अपने हृदय में धारण किया और हस्तिनापुर के सिंहासन पर बैठकर छत्तीस वर्षों तक ऐसा धर्मपूर्ण शासन किया कि संपूर्ण आर्यावर्त में शांति और न्याय पुनः स्थापित हो गया। "
                        "शांति पर्व हमें यही सिखाता है कि जीवन की सबसे कठिन परिस्थितियों में भी कर्तव्य, करुणा और सत्य के मार्ग को कभी नहीं छोड़ना चाहिए। "
                        "साथ ही पितामह की ईमानदार स्वीकारोक्ति हमें सदा स्मरण दिलाती है कि जब कहीं अन्याय हो रहा हो, तो व्यक्तिगत निष्ठा के नाम पर मौन रह जाना भी धर्म के विरुद्ध है। "
                        "यही महाभारत का अमर दर्शन है—जहां धर्म है, वहीं वास्तविक विजय और शाश्वत शांति है।"
                    ),
                    "camera_movement": "Majestic wide pullback shot over peaceful sunrise-lit Hastinapura",
                    "lighting": "Transcendent golden sunrise flooding the horizon",
                    "visual_prompt": "Cinematic 16:9, radiant golden sunrise over peaceful ancient Hastinapura palace and sacred river Ganga, serene majestic closing shot, epic 3D animated cinema"
                }
            ]
            dialogue = [
                {"speaker": "युधिष्ठिर", "line": "हे पितामह! इस रक्तपात के बाद मैं किस मुख से राजसिंहासन स्वीकार करूं?"},
                {"speaker": "पितामह भीष्म", "line": "युधिष्ठिर, क्षत्रिय का धर्म युद्ध से भागना नहीं, बल्कि व्यवस्था और न्याय की पुनर्स्थापना करना है।"}
            ]
        else:
            chapters = [
                {
                    "scene_name": "अंक १: मिथिला की स्वर्णिम सुबह और जनक की प्रतिज्ञा",
                    "narration_hindi": (
                        "मिथिला की वह स्वर्णिम सुबह इतिहास के पन्नों में सदैव के लिए अंकित हो गई, जब विदेहराज महाराज जनक की भव्य यज्ञशाला में संपूर्ण आर्यावर्त के महापराक्रमी राजा और सम्राट एकत्र हुए थे। "
                        "राजा जनक की धर्मपुत्री माता सीता के स्वयंवर का अवसर था, परंतु यह कोई साधारण विवाह सभा नहीं थी, बल्कि शौर्य, मर्यादा और दैवीय पात्रता की सबसे कठिन परीक्षा थी। "
                        "महाराज जनक ने घोषणा की थी कि जो भी वीर भगवान शिव के प्राचीन और अजेय पिनाक धनुष को उठाकर उस पर प्रत्यंचा चढ़ा देगा, उसी के साथ जनकनंदिनी सीता का शुभ विवाह संपन्न होगा। "
                        "सभा में उपस्थित प्रत्येक राजा अपने बाहुबल और विशाल साम्राज्य के गर्व से भरा हुआ था, किंतु उन्हें तनिक भी अनुमान नहीं था कि जिस धनुष को वे साधारण शस्त्र समझ रहे हैं, वह स्वयं देवाधिदेव महादेव का तेज धारण किए हुए है। "
                        "जब आठ पहियों वाली विशाल लोहे की मंजूषा को पांच हजार बलशाली पुरुष खींचते हुए सभा के मध्य लाए, तो धरती कांप उठी और उपस्थित वीरों के चेहरे का रंग उड़ गया।"
                    ),
                    "camera_movement": "Grand sweeping crane shot across Mithila's golden marble courtyard",
                    "lighting": "Radiant morning sunlight with temple incense mist",
                    "visual_prompt": "Cinematic 16:9 widescreen, magnificent ancient palace courtyard of Mithila at sunrise, golden pillars, assembled kings, massive iron chariot box being pulled by hundreds of warriors, epic 8k 3D film render"
                },
                {
                    "scene_name": "अंक २: महादेव के पिनाक धनुष की प्राचीन कथा",
                    "narration_hindi": (
                        "वाल्मीकि रामायण के बालकांड के अनुसार, यह अद्भुत पिनाक धनुष साधारण काष्ठ या धातु से नहीं, बल्कि स्वयं देवशिल्पी विश्वकर्मा द्वारा निर्मित दिव्य आयुध था। "
                        "प्राचीन काल में जब प्रजापति दक्ष ने अपने यज्ञ में भगवान शिव का अपमान किया था, तब क्रोधित महादेव ने इसी प्रचंड धनुष को धारण कर समस्त देवताओं को स्तब्ध कर दिया था। "
                        "बाद में जब देवताओं ने स्तुति करके महादेव को शांत किया, तब भगवान शिव ने यह महाधनुष देवताओं को सौंप दिया, और देवताओं ने इसे महाराज जनक के धर्मात्मा पूर्वज राजा देवरात के पास धरोहर के रूप में सुरक्षित रखवा दिया। "
                        "पीढ़ी दर पीढ़ी मिथिला के राजवंश में इस धनुष की नित्य पूजा चंदन, धूप, दीप और पुष्पों से की जाती रही थी। "
                        "अनेक देव, गंधर्व, असुर, यक्ष और राक्षस भी इस महाधनुष को हिलाने का प्रयास करके परास्त हो चुके थे, तो फिर सामान्य मर्त्य राजाओं के लिए इसकी प्रत्यंचा चढ़ाना असंभव जैसा ही था।"
                    ),
                    "camera_movement": "Slow dramatic orbit around the ancient glowing Pinaka bow resting in its iron chest",
                    "lighting": "Mystical cyan-gold divine energy radiating around ancient sacred weapon",
                    "visual_prompt": "Cinematic 16:9, close-up of the colossal ancient Pinaka bow of Lord Shiva resting inside an ornate iron chest, subtle ethereal blue and gold energy aura, sacred flowers and sandalwood markings, 8k 3D animation"
                },
                {
                    "scene_name": "अंक ३: महर्षि विश्वामित्र के साथ राम और लक्ष्मण का मिथिला आगमन",
                    "narration_hindi": (
                        "ठीक उसी समय अयोध्या के दो तेजस्वी राजकुमार, मर्यादा पुरुषोत्तम श्री राम और उनके अनुज लक्ष्मण, ब्रह्मर्षि विश्वामित्र के साथ ताड़का वध और सिद्धाश्रम के यज्ञ की रक्षा पूर्ण करके मिथिला पधारे थे। "
                        "वाल्मीकि रामायण बताती है कि श्री राम उस समय मात्र किशोर अवस्था में थे—उनके शरीर का रंग श्याम मेघ जैसा, नेत्र कमलदल के समान विशाल और मुखमंडल पर अलौकिक शांति विराजमान थी। "
                        "जब महाराज जनक ने महर्षि विश्वामित्र का स्वागत किया और दोनों राजकुमारों के तेज को देखा, तो वे विस्मित होकर पूछ बैठे कि ये देवकुमारों जैसे दिखने वाले दो तेजस्वी बालक कौन हैं? "
                        "महर्षि विश्वामित्र ने शांत मुस्कान के साथ परिचय दिया कि ये चक्रवर्ती सम्राट दशरथ के महापराक्रमी पुत्र राम और लक्ष्मण हैं, जो आपके पास रखे शिव के उस महान धनुष के दर्शन की इच्छा लेकर आए हैं। "
                        "राजा जनक ने अत्यंत आदरपूर्वक दोनों राजकुमारों को आसन दिया और अपने सेवकों को वह विशाल लौह मंजूषा सभा में लाने का आदेश दिया।"
                    ),
                    "camera_movement": "Tracking shot following Sage Vishwamitra with young Rama and Lakshmana entering the court",
                    "lighting": "Warm sacred sunlight illuminating Rama's calm serene expression",
                    "visual_prompt": "Cinematic 16:9, Sage Vishwamitra arriving in Mithila palace with young Lord Rama in serene dignified poise and Lakshmana beside him, King Janaka welcoming them with folded hands, regal golden lighting"
                },
                {
                    "scene_name": "अंक ४: अहंकारी राजाओं की पराजय और सभा का सन्नाटा",
                    "narration_hindi": (
                        "धनुष के प्रकट होते ही सभा में बैठे अनेक महाबली राजाओं ने एक-एक करके अपने बल का प्रदर्शन करना आरंभ किया। "
                        "कुछ सम्राट अत्यंत दंभ के साथ उठे, अपनी भुजाओं को ठोंका और पूरे वेग से उस पिनाक धनुष को पकड़कर उठाने का प्रयास करने लगे। "
                        "किंतु यह क्या! वे जितना अधिक बल लगाते, धनुष उतना ही अचल और पर्वत के समान भारी प्रतीत होता—उसका एक सिरा भी तिल मात्र नहीं हिला। "
                        "दस-दस, बीस-बीस राजा एक साथ प्रयास करके भी थककर पसीने से लथपथ हो गए और लज्जित होकर अपने-अपने आसनों पर लौट आए। "
                        "देखते ही देखते पूरी यज्ञशाला में गहरा सन्नाटा छा गया; जिन राजाओं का अहंकार आकाश छू रहा था, वे सभी सिर झुकाकर मौन बैठ गए।"
                    ),
                    "camera_movement": "Dynamic medium cuts showing proud kings struggling and failing to budge the bow",
                    "lighting": "Dramatic high-contrast amber lighting emphasizing effort and humiliation",
                    "visual_prompt": "Cinematic 16:9, heavily armored ancient Indian kings straining with all their might against the immovable colossal Pinaka bow, sweat and shock on their faces, silent tense royal assembly"
                },
                {
                    "scene_name": "अंक ५: महाराज जनक की व्याकुलता और प्रतिज्ञा का संकट",
                    "narration_hindi": (
                        "संपूर्ण भूमंडल से आए महावीरों को इस प्रकार असफल होते देखकर महाराज जनक का हृदय गहरी चिंता और व्याकुलता से भर उठा। "
                        "रामचरितमानस में गोस्वामी तुलसीदास ने इस क्षण की भावात्मक पीड़ा को बड़े मार्मिक शब्दों में चित्रित किया है, जबकि वाल्मीकि रामायण में जनक अत्यंत गंभीरता से अपनी कठोर प्रतिज्ञा का उल्लेख करते हैं। "
                        "राजा जनक सोचने लगे कि क्या इस संपूर्ण पृथ्वी पर अब कोई ऐसा पराक्रमी, धर्मात्मा और योग्य वर शेष नहीं रहा जो भगवान शिव के इस धनुष पर प्रत्यंचा चढ़ा सके? "
                        "यदि मेरी प्रतिज्ञा अपूर्ण रह गई, तो क्या मेरी प्राणप्रिय पुत्री सीता आजीवन अविवाहित रह जाएगी—यही चिंता जनक के मुख पर गहरी छाया बनकर छा गई। "
                        "उधर सभा के एक कोने में माता सीता और उनकी सखियां मौन होकर भगवान शिव और माता पार्वती से मन ही मन प्रार्थना कर रही थीं कि इस कठिन घड़ी में धर्म और मर्यादा की रक्षा हो।"
                    ),
                    "camera_movement": "Slow empathetic close-up on King Janaka's worried face shifting toward the silent assembly",
                    "lighting": "Soft shadowed palace interior with poignant warm rim light",
                    "visual_prompt": "Cinematic 16:9, King Janaka sitting thoughtfully on his throne in deep concern, royal assembly hushed in silence, grand sandstone pillars casting long dramatic shadows"
                },
                {
                    "scene_name": "अंक ६: महर्षि विश्वामित्र की आज्ञा — उत्तिष्ठ राम!",
                    "narration_hindi": (
                        "जब पूरी सभा निराशा के अंधकार में डूब चुकी थी, तब शांत, निर्विकार और दिव्य दृष्टि से सब कुछ देख रहे महर्षि विश्वामित्र ने अपना गंभीर स्वर उठाया। "
                        "वाल्मीकि रामायण के बालकांड के सरसठवें सर्ग में वर्णित है कि विश्वामित्र ने अत्यंत सहज किंतु प्रभावशाली शब्दों में श्री राम की ओर देखकर आज्ञा दी—हे वत्स राम, उठो और इस महाधनुष को देखो। "
                        "इस एक वाक्य में न कोई दंभ था, न कोई चुनौती का स्वर, केवल गुरु का अटूट विश्वास और दैवीय संकल्प की गूंज थी। "
                        "श्री राम ने तुरंत उठकर पहले अपने गुरुदेव महर्षि विश्वामित्र के चरणों में मस्तक झुकाकर आशीर्वाद लिया और फिर महाराज जनक की ओर विनम्रता से अनुमति मांगी। "
                        "श्री राम की चाल में न कोई उतावलापन था, न ही किसी को नीचा दिखाने का अभिमान; वे ऐसे आगे बढ़ रहे थे मानो शांत गजराज किसी पवित्र सरोवर की ओर जा रहा हो।"
                    ),
                    "camera_movement": "Heroic low-angle tracking shot as Lord Rama rises calmly and walks toward the bow",
                    "lighting": "Golden sunbeams breaking through palace arches directly onto Rama",
                    "visual_prompt": "Cinematic 16:9, Sage Vishwamitra blessing young Lord Rama with raised hand, Rama stepping forward with calm serene confidence and radiant golden aura, epic 3D mythological cinema"
                },
                {
                    "scene_name": "अंक ७: धनुष का स्पर्श और सहज उत्थान",
                    "narration_hindi": (
                        "जैसे ही प्रभु श्री राम उस आठ पहियों वाली लौह मंजूषा के समीप पहुंचे, समस्त सभा के लोग अपनी पलकें झपकाना तक भूल गए। "
                        "श्री राम ने पहले उस पवित्र शिवधनुष को मन ही मन प्रणाम किया और फिर महाराज जनक तथा गुरु विश्वामित्र से कहा कि आपकी आज्ञा से मैं इस महाधनुष का स्पर्श कर इसे उठाने और प्रत्यंचा चढ़ाने का प्रयास करता हूं। "
                        "अगले ही क्षण वह अलौकिक घटना घटी जिसे देखकर हजारों उपस्थित लोग दंग रह गए। "
                        "जिस धनुष को पांच हजार बलशाली वीर केवल खींचकर ला सके थे, उसी पिनाक महाधनुष को धर्मात्मा श्री राम ने मध्य भाग से पकड़कर एक ही पल में ऐसे उठा लिया जैसे कोई बालक कमल का पुष्प उठा लेता है। "
                        "वाल्मीकि जी लिखते हैं—निमेषान्तरमात्रेण तोलयामास वीर्यवान्—अर्थात् पलक झपकते ही श्री राम ने उस पर्वत समान भारी धनुष को हवा में सहजता से तौल दिया।"
                    ),
                    "camera_movement": "Dramatic slow-motion upward tilt as Rama effortlessly lifts the colossal bow",
                    "lighting": "Brilliant celestial flare illuminating the bow and Rama's calm face",
                    "visual_prompt": "Cinematic 16:9, Lord Rama effortlessly lifting the massive glowing Pinaka bow with serene composure, awe-struck kings watching in the background, dramatic floating golden dust particles, 8k 3D render"
                },
                {
                    "scene_name": "अंक ८: चरमोत्कर्ष — प्रत्यंचा का खिंचाव और प्रलयंकारी धनुर्भंग",
                    "narration_hindi": (
                        "धनुष को उठाने के बाद श्री राम ने उस पर दिव्य प्रत्यंचा बांधी और अत्यंत सहज मुद्रा में उस डोरी को अपने कान तक खींचा। "
                        "संपूर्ण सभा में श्वास थम गई; आकाश में देवगण, ऋषि और गंधर्व उस अद्वितीय क्षण के साक्षी बनने के लिए एकत्र हो गए। "
                        "जैसे ही प्रभु श्री राम ने प्रत्यंचा को पूर्ण वेग से खींचा, उस अपार बल और दैवीय खिंचाव को वह प्राचीन महाधनुष सहन न कर सका और प्रचंड वज्रपात जैसी गर्जना के साथ मध्य से दो टुकड़ों में टूट गया! "
                        "उस धनुष के टूटने की ध्वनि इतनी भयानक थी मानो कोई विशाल पर्वत फट पड़ा हो या आकाश से सहस्रों बिजलियां एक साथ गिर पड़ी हों। "
                        "वाल्मीकि रामायण के अनुसार, उस प्रलयंकारी नाद से मिथिला की संपूर्ण धरती कांप उठी और महर्षि विश्वामित्र, महाराज जनक तथा राम-लक्ष्मण को छोड़कर सभा के अधिकांश लोग भय और विस्मय से मूर्छित हो गए।"
                    ),
                    "camera_movement": "Explosive kinetic zoom-out on the exact instant the bow snaps in two with shockwave",
                    "lighting": "Blinding lightning-white and golden shockwave burst across the entire courtyard",
                    "visual_prompt": "Cinematic 16:9, climactic moment the colossal Pinaka bow snaps cleanly in half in Lord Rama's hands, brilliant divine golden shockwave and celestial sparks filling Mithila courtyard, epic 8k 3D action"
                },
                {
                    "scene_name": "अंक ९: जनक का हर्ष, सीता का वरण और देवताओं की पुष्पवर्षा",
                    "narration_hindi": (
                        "जब वह महागर्जना शांत हुई और सभा के लोग पुनः सचेत हुए, तो संपूर्ण मिथिला नगरी हर्ष और जयघोष से गूंज उठी। "
                        "महाराज जनक की आंखों से आनंद के अश्रु बह निकले; उन्होंने हाथ जोड़कर महर्षि विश्वामित्र से कहा कि आज मेरा कुल धन्य हो गया और मेरी प्रतिज्ञा अपनी सर्वोत्तम परिणति को प्राप्त हुई है। "
                        "जनक ने कहा कि प्रभु श्री राम का यह अलौकिक पराक्रम न केवल अकल्पनीय है, बल्कि उनकी शांत विनम्रता ने यह सिद्ध कर दिया कि वे ही मेरी पुत्री सीता के सर्वथा योग्य वर हैं। "
                        "आकाश से देवताओं ने दिव्य दुंदुभियां बजाईं और सुगंधित पुष्पों की वर्षा आरंभ हो गई। "
                        "राजा जनक ने तुरंत अयोध्या नरेश महाराज दशरथ को यह मंगल समाचार भेजने के लिए अपने दूत रवाना किए, जिससे दोनों महान राजवंशों के पवित्र मिलन का उत्सव विधिवत संपन्न हो सके।"
                    ),
                    "camera_movement": "Sweeping celebratory pan across showering heavenly petals and rejoicing Mithila",
                    "lighting": "Radiant warm celebratory golden sunlight and soft pink-gold flower petals",
                    "visual_prompt": "Cinematic 16:9, divine shower of golden and rose petals falling from the sky over Mithila palace, King Janaka bowing joyfully before Sage Vishwamitra and Lord Rama, grand celebratory atmosphere"
                },
                {
                    "scene_name": "अंक १०: धनुर्भंग का दार्शनिक संदेश — अहंकार नहीं, मर्यादा की विजय",
                    "narration_hindi": (
                        "मित्रों, मिथिला का यह धनुर्भंग केवल शारीरिक शक्ति के प्रदर्शन की कोई साधारण कथा नहीं है, बल्कि यह मानव जीवन के लिए एक अत्यंत गहरा आध्यात्मिक संदेश समेटे हुए है। "
                        "जो महाधनुष अहंकार, क्रोध और शक्ति के प्रदर्शन से टस से मस नहीं हुआ, वही धनुष गुरु के प्रति समर्पण, शांत चित्त और विनम्र मर्यादा के स्पर्श मात्र से सहज ही झुक गया। "
                        "श्री राम ने न किसी राजा का उपहास किया, न अपनी शक्ति का बखान किया, और न ही गुरु की आज्ञा के बिना एक पग भी आगे बढ़ाया। "
                        "सच्ची महानता कभी शोर नहीं मचाती—वह शांत, संतुलित और धर्म के प्रति समर्पित होती है। "
                        "जब भी जीवन में हमारे सामने कोई असंभव दिखने वाली चुनौती आए, तो अहंकार को त्यागकर धैर्य, गुरु-सम्मान और कर्तव्यनिष्ठा के साथ आगे बढ़ना ही श्री राम के आदर्श का वास्तविक अनुसरण है। बोलो सियावर रामचंद्र की जय!"
                    ),
                    "camera_movement": "Slow ascending wide shot over sunlit Mithila temples into radiant skies",
                    "lighting": "Transcendent golden dawn light symbolizing eternal dharma",
                    "visual_prompt": "Cinematic 16:9, majestic aerial pullback over golden sunlit ancient Mithila temples and sacred banners waving gently in the morning breeze, serene transcendent closing shot, 8k 3D cinema"
                }
            ]
            dialogue = [
                {"speaker": "राजा जनक", "line": "हे महर्षि! क्या इस संपूर्ण भूमंडल पर कोई ऐसा वीर नहीं जो पिनाक धनुष को स्पर्श भी कर सके?"},
                {"speaker": "महर्षि विश्वामित्र", "line": "धैर्य रखें राजन्! भगवान के संकल्प का समय आ पहुंचा है। वत्स राम! आगे बढ़ो।"}
            ]

        hook = chapters[0]["narration_hindi"]
        body_chapters = chapters[1:-2]
        narrative_body = "\n\n".join(c["narration_hindi"] for c in body_chapters)
        climax = chapters[-2]["narration_hindi"]
        conclusion = chapters[-1]["narration_hindi"]

        full_screenplay = "\n\n".join(
            f"[{c['scene_name']}]\n{c['narration_hindi']}" for c in chapters
        )

        # Estimate realistic spoken duration at ~140 Hindi words/min (~2.33 words/sec) + scene pauses
        total_words = sum(len(c["narration_hindi"].split()) for c in chapters)
        estimated_duration_sec = round((total_words / 2.33) + (len(chapters) * 0.8), 1)

        return {
            "id": f"script_{uuid.uuid4().hex[:10]}",
            "format": "LONG_FORM",
            "opening_hook_hindi": hook,
            "narrative_body_hindi": narrative_body,
            "climax_hindi": climax,
            "conclusion_hindi": conclusion,
            "chapters": chapters,
            "dialogue_excerpts": dialogue,
            "full_screenplay_devanagari": full_screenplay,
            "word_count": total_words,
            "estimated_duration_sec": estimated_duration_sec
        }
