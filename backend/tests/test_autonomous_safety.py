import json
from pathlib import Path
import pytest

from backend.app.modules.mythology.source_library import SourceLibrary
from backend.app.modules.mythology.episodic_ledger import (
    EpisodicLedger,
    RAMAYANA_SERIES,
    MAHABHARATA_SERIES,
)
from backend.app.modules.qc.multimodal_qa import PostRenderMultimodalQA
from backend.app.agents.director_agent import ProductionDirectorAgent
from backend.app.agents.social_media_manager_agent import SocialMediaManagerAgent


def test_source_library_prevents_ramayana_nishadaraj_misrouting():
    """Ep 5 Van Gaman mentions Nishadaraj Guha; must route to Ramayana, never Mahabharata Bhishma Pratigya."""
    src = SourceLibrary.get_canonical_source(
        "श्री राम का वन गमन: सरयू तट पर अयोध्यावासियों का विलाप और निषादराज मिलन",
        track="RAMAYANA",
    )
    assert src["epic_name"] == "Valmiki Ramayana"


def test_source_library_mahabharata_never_defaults_to_ramayana():
    """Any Mahabharata topic must stay grounded in Mahabharata canon, never Valmiki Ramayana pilot."""
    src = SourceLibrary.get_canonical_source("महाभारत का विशेष प्रसंग", track="MAHABHARATA")
    assert src["epic_name"] == "Mahabharata"


def test_episodic_ledger_extended_and_no_silent_ep01_loop(tmp_path, monkeypatch):
    """Verify Ep 11+ coverage and fail-closed behavior instead of silently wrapping back to Ep 1."""
    assert len(RAMAYANA_SERIES) >= 25
    assert len(MAHABHARATA_SERIES) >= 20

    all_ids = [e["id"] for e in RAMAYANA_SERIES] + [e["id"] for e in MAHABHARATA_SERIES]
    fake_progress = tmp_path / "episodic_progress.json"
    fake_progress.write_text(json.dumps({"completed_ids": all_ids, "daily_slots": {}}), encoding="utf-8")
    monkeypatch.setattr("backend.app.modules.mythology.episodic_ledger.PROGRESS_FILE", fake_progress)

    with pytest.raises(RuntimeError, match="refusing to silently loop back to Episode 1"):
        EpisodicLedger.get_next_topic(track="RAMAYANA")


def test_multimodal_qa_fails_closed_on_missing_video(tmp_path):
    """Post-render multimodal QA must fail closed when master video is missing."""
    res = PostRenderMultimodalQA.inspect_rendered_video(
        video_path=tmp_path / "missing.mp4",
        topic={"track": "RAMAYANA", "episode_num": 7, "title_hindi": "शूर्पणखा"},
    )
    assert res["passed"] is False


def test_header_badge_renders_png_without_error(tmp_path):
    out = tmp_path / "badge.png"
    ProductionDirectorAgent.create_header_badge("RAMAYANA", 7, out)
    assert out.exists() and out.stat().st_size > 2000


def test_atomic_three_platform_certification_requires_all_channels():
    sm = SocialMediaManagerAgent()
    incomplete = sm.verify_publication_status(
        episode_id="ramayana_ep07",
        youtube_res={"youtube_video_id": "abc123"},
        meta_res={"instagram_media_id": "ig_1", "facebook_error": "timeout"},
    )
    assert incomplete["certified_published"] is False

    complete = sm.verify_publication_status(
        episode_id="ramayana_ep07",
        youtube_res={"youtube_video_id": "abc123"},
        meta_res={"instagram_media_id": "ig_1", "facebook_video_id": "fb_1"},
    )
    assert complete["certified_published"] is True
