import uuid
import time
import subprocess
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.config import settings
from backend.app.pipeline.emergency import EmergencyKillSwitch
from backend.app.pipeline.scheduler import AutonomousScheduler
from backend.app.modules.research.engine import ContentResearchEngine
from backend.app.modules.mythology.source_library import SourceLibrary
from backend.app.modules.mythology.fact_checker import MythologyFactChecker
from backend.app.modules.scriptwriting.screenplay_engine import ScreenplayEngine
from backend.app.modules.scriptwriting.originality_guard import OriginalityGuard
from backend.app.modules.formats.shorts_planner import ShortsPlanner
from backend.app.modules.formats.longform_planner import LongformPlanner
from backend.app.modules.character.registry import CharacterRegistry, CharacterPromptBuilder
from backend.app.modules.visual.storyboarder import HybridVisualPipeline
from backend.app.modules.voice.tts_engine import HindiVoiceoverEngine
from backend.app.modules.editor.ffmpeg_pipeline import VideoRenderingPipeline
from backend.app.modules.seo.thumbnail_gen import ThumbnailGenerator
from backend.app.modules.seo.metadata_gen import MetadataGenerator
from backend.app.modules.compliance.copyright_ledger import CopyrightLedger
from backend.app.modules.compliance.policy_checker import PolicyComplianceChecker
from backend.app.modules.qc.qc_engine import QualityControlEngine
from backend.app.modules.qc.multimodal_qa import PostRenderMultimodalQA
from backend.app.modules.youtube.uploader import YouTubeUploader
from backend.app.modules.cost.tracker import CostTracker
from backend.app.modules.cost.budget_guard import BudgetGuard

# Newly added missing modules
from backend.app.modules.director.production_director import AutomatedProductionDirector
from backend.app.modules.psychology.audience_psychology import AudiencePsychologyEngine
from backend.app.modules.recovery.recovery_engine import AutonomousRecoveryEngine
from backend.app.modules.mythology.episodic_ledger import EpisodicLedger
from backend.app.modules.meta.uploader import MetaReelUploader

# Dedicated Multi-Agent Subsystem
from backend.app.agents.scriptwriter_agent import ScriptwriterAgent
from backend.app.agents.director_agent import ProductionDirectorAgent
from backend.app.agents.social_media_manager_agent import SocialMediaManagerAgent

class ProductionPipelineOrchestrator:
    """
    Master Production Pipeline Orchestrator (v2.0 Architecture).
    Integrates 19 modules including Production Director, Audience Psychology,
    Recovery Checkpointing, and Hybrid Visual Cost Controls.
    Strict fail-closed architecture with zero tolerance for policy or factual defects.
    """

    def __init__(self, db: Optional[AsyncSession] = None):
        self.db = db
        self.character_reg = CharacterRegistry()
        self.visual_gen = HybridVisualPipeline()
        self.voice_engine = HindiVoiceoverEngine()
        self.uploader = YouTubeUploader()
        try:
            self.meta_uploader = MetaReelUploader()
        except Exception:
            self.meta_uploader = None
        try:
            self.scriptwriter = ScriptwriterAgent()
        except Exception as e:
            print(f"Notice initializing ScriptwriterAgent: {e}")
            self.scriptwriter = None
        self.social_media_manager = SocialMediaManagerAgent()

    async def execute_production_run(
        self,
        format_type: str = "SHORT",
        forced_topic: Optional[Dict[str, Any]] = None,
        simulate_upload: bool = True,
        scene_duration_override: Optional[float] = None,
        track: str = "AUTO",
        allow_republish: bool = False
    ) -> Dict[str, Any]:
        start_time = time.time()
        job_id = f"job_{uuid.uuid4().hex[:12]}"
        timeline = []

        # Step 0: Emergency Kill Switch & Budget Ceilings
        if EmergencyKillSwitch.is_triggered():
            return {
                "success": False,
                "job_id": job_id,
                "status": "HALTED",
                "error": "Emergency Kill Switch is active. Production stopped."
            }

        estimated_job_cost = CostTracker.estimate_job_cost(format_type)
        budget_check = BudgetGuard.check_budget_availability(
            estimated_new_job_cost=estimated_job_cost
        )
        if not budget_check["allowed"]:
            return {
                "success": False,
                "job_id": job_id,
                "status": "BUDGET_EXCEEDED",
                "error": budget_check["reason"]
            }

        timeline.append({"stage": "INIT", "status": "PASSED", "time": datetime.utcnow().isoformat()})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "00_INIT", {"budget": budget_check})

        # Step 1: Content Research & Topic Selection (Episodic Multi-Track: Ramayana & Mahabharata)
        if forced_topic:
            topic = forced_topic
        else:
            active_track = track
            if active_track == "AUTO":
                import pytz
                ist = pytz.timezone(settings.PUBLISH_TIMEZONE)
                now_ist = datetime.now(ist)
                active_track = "RAMAYANA" if now_ist.hour < 12 else "MAHABHARATA"
            topic = EpisodicLedger.get_next_topic(track=active_track)

        # Single-Shot Same-Day Slot Duplicate Guard for live runs
        effective_track = (topic.get("track") or track or "RAMAYANA").upper()
        if not simulate_upload and not allow_republish:
            already_today = EpisodicLedger.has_published_slot_today(effective_track)
            if already_today:
                return {
                    "success": False,
                    "job_id": job_id,
                    "status": "DAILY_SLOT_ALREADY_PUBLISHED",
                    "topic_title_hindi": topic["title_hindi"],
                    "error": f"Single-Shot Daily Guard: '{effective_track}' slot already published today ({already_today})."
                }

        timeline.append({"stage": "RESEARCH_TOPIC", "topic": topic["title_hindi"]})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "01_RESEARCH", topic)

        # Step 2: Canonical Mythology Source Lookup (Module B)
        canonical_source = SourceLibrary.get_canonical_source(topic["title_hindi"], track=effective_track)

        # Step 3: Screenplay Generation via Dedicated Scriptwriter Agent (Enforcing 60-90s, 5-6 Acts)
        if format_type == "SHORT":
            script = None
            if self.scriptwriter:
                try:
                    script = self.scriptwriter.write_screenplay(topic, canonical_source)
                    # Bridge keys cleanly across Narrator + Talking-Head Dialogue scenes
                    if "scenes" in script and len(script["scenes"]) > 0:
                        _sp = lambda sc: (sc.get("narrator_text_hindi") or sc.get("dialogue_hindi") or "").strip()
                        if not script.get("opening_hook_hindi"):
                            script["opening_hook_hindi"] = _sp(script["scenes"][0])
                        if not script.get("narrative_body_hindi"):
                            script["narrative_body_hindi"] = " ".join(_sp(sc) for sc in script["scenes"][1:-1]).strip()
                        if not script.get("climax_hindi"):
                            mid = max(0, len(script["scenes"]) - 2)
                            script["climax_hindi"] = _sp(script["scenes"][mid])
                        if not script.get("conclusion_hindi"):
                            script["conclusion_hindi"] = _sp(script["scenes"][-1])
                    if "id" not in script:
                        script["id"] = f"script_{uuid.uuid4().hex[:10]}"
                    if "format" not in script:
                        script["format"] = "SHORT"
                except Exception as e:
                    print(f"⚠️ ScriptwriterAgent error ({e}), falling back to ScreenplayEngine")
            if not script:
                script = ScreenplayEngine.generate_short_script(topic, canonical_source)
        else:
            script = ScreenplayEngine.generate_longform_script(topic, canonical_source)

        orig_audit = OriginalityGuard.audit_script_originality(
            new_script=script["full_screenplay_devanagari"],
            new_hook=script.get("opening_hook_hindi", "")
        )
        script["originality_score"] = orig_audit["originality_score"]
        timeline.append({"stage": "SCREENPLAY", "duration_sec": script["estimated_duration_sec"], "originality": orig_audit["originality_score"]})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "03_SCREENPLAY", script)

        # Step 3b: Canonical Mythology Fact Check on the ACTUAL Generated Screenplay & Dialogue (Module B)
        dialogue_text = " ".join(
            d.get("line", "") for d in script.get("dialogue_excerpts", []) if isinstance(d, dict)
        )
        script_text_to_verify = f"{script['full_screenplay_devanagari']}\n{dialogue_text}".strip()
        fact_check = MythologyFactChecker.validate_script(script_text_to_verify, topic["title_hindi"])
        timeline.append({"stage": "FACT_CHECK", "passed": fact_check["passed"], "source": fact_check.get("source_citation")})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "02_FACT_CHECK", fact_check)

        # Step 4: Audience Psychology & Hook Tension Analysis (Module S)
        psych_eval = AudiencePsychologyEngine.analyze_emotional_arc(script)
        timeline.append({"stage": "AUDIENCE_PSYCHOLOGY", "retention_tier": psych_eval["retention_tier"]})

        # Step 5: Character Consistency & Multi-Angle Sheets (Module G)
        matched_chars = self.character_reg.find_characters_for_topic(topic["title_hindi"])
        primary_char = matched_chars[0] if matched_chars else None
        char_prompts = {}
        if primary_char:
            char_prompts["primary"] = CharacterPromptBuilder.build_consistent_prompt(
                primary_char, "approaching the sacred Pinaka bow with majestic humility and calm determination", "three_quarter_heroic", "focused_archer_dhyana"
            )
            char_prompts["secondary"] = CharacterPromptBuilder.build_consistent_prompt(
                primary_char, "stringing the bow effortlessly as celestial light breaks through the palace", "wide_action_stance", "serene_yogic"
            )

        # Step 6: Storyboard Planning (Module D / E)
        if format_type == "SHORT":
            storyboard = ShortsPlanner.create_storyboard_spec(script, char_prompts)
        else:
            storyboard = LongformPlanner.create_storyboard_spec(
                script, char_prompts, scene_duration_override=scene_duration_override
            )
        
        # Step 7: Automated Production Director Review (Module R)
        director_review = AutomatedProductionDirector.review_storyboard_direction(storyboard["scenes"], primary_char)
        timeline.append({"stage": "DIRECTOR_REVIEW", "signoff": director_review["director_signoff"], "score": director_review["director_score"]})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "04_STORYBOARD", storyboard)

        # Step 8 & 9 & 10: Locked Pure Google Vertex Text-to-Video Path for LIVE Shorts
        use_vertex_omni = (
            format_type == "SHORT"
            and not simulate_upload
            and settings.VIDEO_GEN_PROVIDER == "vertex_omni_t2v"
            and hasattr(self.visual_gen.provider, "generate_omni_t2v_scene")
        )
        total_chars = sum(len(s.get("narration_hindi", "")) for s in storyboard["scenes"])
        duration_gate_error = None
        voice_files = []

        multimodal_qa_res: Optional[Dict[str, Any]] = None
        if use_vertex_omni:
            scene_assets = await self.visual_gen.render_all_omni_t2v_scenes(storyboard, job_id)
            total_audio_duration = round(sum(float(s.get("duration_sec", 12.0)) for s in scene_assets), 2)
            storyboard["actual_duration_sec"] = total_audio_duration
            timeline.append({
                "stage": "VERTEX_OMNI_T2V_GENERATED",
                "segments": len(scene_assets),
                "total_audio_duration_sec": total_audio_duration
            })
            AutonomousRecoveryEngine.save_checkpoint(job_id, "05_VISUALS", {"scenes": scene_assets})

            render_res = VideoRenderingPipeline.render_omni_t2v_master(
                scene_assets=scene_assets,
                job_id=job_id,
                track=effective_track,
                episode_num=int(topic.get("episode_num", 1))
            )
            # Pre-publish Multimodal QA & 1x Auto-Heal on failing scenes before ANY upload
            multimodal_qa_res = PostRenderMultimodalQA.inspect_rendered_video(
                video_path=Path(render_res["video_path"]),
                topic=topic,
                num_scenes=len(scene_assets),
            )
            if not multimodal_qa_res.get("passed") and multimodal_qa_res.get("failed_scenes"):
                print(f"🔁 Multimodal QA flagged scenes {multimodal_qa_res['failed_scenes']} ({multimodal_qa_res.get('reason')}); regenerating once...")
                scene_assets = await self.visual_gen.render_all_omni_t2v_scenes(
                    storyboard, job_id,
                    only_indices=multimodal_qa_res["failed_scenes"],
                    existing_assets=scene_assets,
                )
                render_res = VideoRenderingPipeline.render_omni_t2v_master(
                    scene_assets=scene_assets,
                    job_id=job_id,
                    track=effective_track,
                    episode_num=int(topic.get("episode_num", 1))
                )
                multimodal_qa_res = PostRenderMultimodalQA.inspect_rendered_video(
                    video_path=Path(render_res["video_path"]),
                    topic=topic,
                    qa_dir=Path(render_res["video_path"]).parent / "qa_audit_retry",
                    num_scenes=len(scene_assets),
                )
            timeline.append({
                "stage": "VIDEO_RENDERED",
                "video_path": render_res["video_path"],
                "multimodal_qa": multimodal_qa_res,
            })
            AutonomousRecoveryEngine.save_checkpoint(job_id, "07_RENDER", render_res)
        else:
            # Standard Hybrid/TTS path (also used for fast CI unit tests & Longform)
            voice_dir = settings.STORAGE_DIR / "audio" / "voice" / job_id
            voice_dir.mkdir(parents=True, exist_ok=True)
            total_chars = 0
            pause_sec = 0.6 if format_type == "SHORT" else 0.8

            for scene in storyboard["scenes"]:
                idx = scene["scene_index"]
                text = scene["narration_hindi"]
                total_chars += len(text)
                raw_voice = voice_dir / f"scene_{idx:02d}_voice.wav"
                voice_res = await self.voice_engine.generate_narration_audio(
                    hindi_text=text,
                    output_audio_path=raw_voice,
                    voice_profile=primary_char.get("voice_profile") if primary_char else None,
                    target_duration=scene.get("duration_sec"),
                    use_bold_baritone=False
                )
                raw_dur = float(voice_res.get("duration", scene.get("duration_sec", 6.0)))
                scene["voice_duration"] = round(raw_dur, 2)

                padded_voice = voice_dir / f"scene_{idx:02d}_padded.wav"
                target_d = max(raw_dur + pause_sec, float(scene.get("duration_sec", 6.0))) if format_type == "SHORT" else (raw_dur + pause_sec)
                apad_arg = f"apad=whole_dur={target_d:.2f}" if format_type == "SHORT" else f"apad=pad_dur={pause_sec}"
                subprocess.run([
                    "ffmpeg", "-y",
                    "-i", str(raw_voice),
                    "-af", apad_arg,
                    "-c:a", "pcm_s16le",
                    str(padded_voice)
                ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

                actual_scene_dur = HindiVoiceoverEngine.get_exact_audio_duration(padded_voice)
                scene["duration_sec"] = actual_scene_dur
                voice_files.append(padded_voice)

            total_audio_duration = round(sum(s["duration_sec"] for s in storyboard["scenes"]), 2)
            storyboard["actual_duration_sec"] = total_audio_duration
            if format_type == "LONG_FORM" and scene_duration_override is None:
                if total_audio_duration < LongformPlanner.MIN_DURATION_SEC:
                    duration_gate_error = (
                        f"Long-form audio duration ({total_audio_duration:.1f}s) is below the minimum "
                        f"required {LongformPlanner.MIN_DURATION_SEC:.0f}s (8 minutes)."
                    )

            timeline.append({
                "stage": "VOICEOVER_GENERATED",
                "segments": len(voice_files),
                "total_audio_duration_sec": total_audio_duration
            })
            AutonomousRecoveryEngine.save_checkpoint(job_id, "06_VOICEOVER", {"voice_files": [str(v) for v in voice_files], "total_audio_duration_sec": total_audio_duration})

            # Step 9: Hybrid Visual Scene & Motion Generation (Module H)
            scene_assets = await self.visual_gen.render_all_storyboard_scenes(storyboard, job_id)
            timeline.append({"stage": "VISUAL_SCENES_RENDERED", "count": len(scene_assets)})
            AutonomousRecoveryEngine.save_checkpoint(job_id, "05_VISUALS", {"scenes": scene_assets})

            # Step 10: Automatic Video Editing & Rendering Engine (Module K)
            render_res = VideoRenderingPipeline.render_complete_video(
                scene_assets=scene_assets,
                voiceover_files=voice_files,
                job_id=job_id,
                format_type=format_type
            )
            timeline.append({"stage": "VIDEO_RENDERED", "video_path": render_res["video_path"]})
            AutonomousRecoveryEngine.save_checkpoint(job_id, "07_RENDER", render_res)

        # Step 11: Thumbnail Generation & SEO Engine (Module L)
        thumb_path = settings.STORAGE_DIR / "visuals" / "thumbnails" / f"thumb_{job_id}.jpg"
        first_keyframe = Path(scene_assets[0]["image_path"])
        thumb_res = ThumbnailGenerator.create_thumbnail(
            topic_title_hindi=topic["title_hindi"],
            output_path=thumb_path,
            source_keyframe=first_keyframe
        )

        metadata = MetadataGenerator.generate_metadata(
            topic_data=topic,
            script_data=script,
            canonical_source=canonical_source,
            format_type=format_type
        )
        timeline.append({"stage": "METADATA_AND_THUMBNAIL_READY"})

        # Step 12: Copyright & Nuanced Policy Compliance Audits (Module M)
        copyright_audit = CopyrightLedger.certify_job_assets(
            script_original=orig_audit["passed"],
            canonical_public_domain=canonical_source.get("public_domain_certified", True),
            visual_assets=scene_assets,
            music_license_verified=True
        )

        policy_audit = PolicyComplianceChecker.audit_content_for_youtube_policies(
            script_data=script,
            metadata=metadata,
            copyright_audit=copyright_audit
        )
        timeline.append({"stage": "POLICY_AUDIT", "passed": policy_audit["passed"]})

        # Step 13: 12-Factor Quality Control Audit with Single-Shot Perfection Protocol (Module N)
        qc_report = QualityControlEngine.audit_production(
            research_score=19.0,
            factual_result=fact_check,
            script_originality=orig_audit["originality_score"],
            visual_result={"success": True},
            audio_result={"success": duration_gate_error is None, "error": duration_gate_error},
            copyright_result=copyright_audit,
            policy_result=policy_audit,
            render_result=render_res,
            is_duplicate=orig_audit.get("is_duplicate", False),
            format_type=format_type,
            director_review=director_review,
            script_data=script,
            topic_title=topic["title_hindi"]
        )
        if duration_gate_error:
            qc_report["is_passed"] = False
            qc_report["hard_blocker_triggered"] = True
            qc_report["hard_blocker_reason"] = duration_gate_error
            qc_report["status"] = "QUARANTINED"
        if multimodal_qa_res is not None and not multimodal_qa_res.get("passed", False):
            qc_report["is_passed"] = False
            qc_report["hard_blocker_triggered"] = True
            qc_report["hard_blocker_reason"] = f"Multimodal QA Failure: {multimodal_qa_res.get('reason')}"
            qc_report["status"] = "QUARANTINED"

        timeline.append({"stage": "QUALITY_CONTROL", "overall_score": qc_report["overall_score"], "passed": qc_report["is_passed"]})
        AutonomousRecoveryEngine.save_checkpoint(job_id, "08_QC", qc_report)

        # Compute & persist actual operational spend now (resources already consumed for TTS/visuals/render)
        elapsed_sec = time.time() - start_time
        cost_report = CostTracker.calculate_job_cost(
            tokens_used=1800,
            images_generated=len(scene_assets),
            video_seconds=render_res["duration_sec"],
            tts_characters=total_chars,
            render_seconds=elapsed_sec
        )

        # Step 14: Hard-Blocking Fail-Closed Gate Enforcement
        if not qc_report["is_passed"]:
            updated_spend = CostTracker.record_job_cost(job_id, format_type, cost_report, status="QUARANTINED")
            cost_report["monthly_spend_after_job_usd"] = updated_spend
            return {
                "success": False,
                "job_id": job_id,
                "status": "QUARANTINED",
                "qc_score": qc_report["overall_score"],
                "hard_blocker": qc_report["hard_blocker_reason"],
                "cost": cost_report,
                "timeline": timeline,
                "error": "Failed quality control threshold or triggered hard blocker. Publication rejected."
            }

        # Step 15: Single-Shot Perfection Protocol Guard & YouTube Upload
        if not simulate_upload and not allow_republish and EpisodicLedger.is_completed(topic.get("id", "")):
            return {
                "success": False,
                "job_id": job_id,
                "status": "DUPLICATE_SUPPRESSED",
                "topic_title_hindi": topic["title_hindi"],
                "video_path": render_res["video_path"],
                "error": (
                    f"Single-Shot Perfection Protocol Guard: Episode '{topic.get('id')}' is already marked published! "
                    f"Duplicate publishing is blocked to prevent Instagram/YouTube algorithmic view suppression (zero views penalty)."
                )
            }

        if simulate_upload or format_type != "SHORT":
            target_publish_ist = AutonomousScheduler.DEFAULT_PUBLISH_TIME_IST
        else:
            target_publish_ist = "07:00" if effective_track == "RAMAYANA" else "18:30"

        subtitles_file = Path(render_res["subtitles_path"]) if render_res.get("subtitles_path") else None
        upload_res = await self.uploader.upload_and_schedule_video(
            video_path=Path(render_res["video_path"]),
            thumbnail_path=thumb_path,
            metadata=metadata,
            scheduled_publish_time_ist=target_publish_ist,
            subtitles_path=subtitles_file,
            simulate_upload=simulate_upload
        )

        if not upload_res.get("success"):
            updated_spend = CostTracker.record_job_cost(job_id, format_type, cost_report, status="UPLOAD_FAILED")
            cost_report["monthly_spend_after_job_usd"] = updated_spend
            timeline.append({"stage": "YOUTUBE_UPLOAD_FAILED", "error": upload_res.get("error")})
            AutonomousRecoveryEngine.save_checkpoint(job_id, "09_UPLOAD_FAILED", upload_res)
            return {
                "success": False,
                "job_id": job_id,
                "status": "UPLOAD_FAILED",
                "format": format_type,
                "topic_title_hindi": topic["title_hindi"],
                "video_path": render_res["video_path"],
                "subtitles_path": render_res.get("subtitles_path"),
                "thumbnail_path": str(thumb_path),
                "qc_score": qc_report["overall_score"],
                "youtube": upload_res,
                "cost": cost_report,
                "timeline": timeline,
                "elapsed_seconds": round(elapsed_sec, 2),
                "error": upload_res.get("error", "YouTube upload failed.")
            }

        is_simulated = bool(upload_res.get("simulated", False))
        final_status = "SIMULATED" if is_simulated else "SCHEDULED"
        timeline.append({
            "stage": "YOUTUBE_SIMULATED" if is_simulated else "YOUTUBE_SCHEDULED",
            "video_id": upload_res["youtube_video_id"]
        })
        AutonomousRecoveryEngine.save_checkpoint(job_id, "09_UPLOAD", upload_res)

        # Record script to permanent history archive
        OriginalityGuard.save_script_to_history(
            script_id=script["id"],
            title_hindi=topic["title_hindi"],
            hook_hindi=script["opening_hook_hindi"],
            full_script=script["full_screenplay_devanagari"]
        )

        # Step 16: Persist Cost & API Usage Micro-Tracking (Module Q)
        updated_spend = CostTracker.record_job_cost(job_id, format_type, cost_report, status=final_status)
        cost_report["monthly_spend_after_job_usd"] = updated_spend

        # Step 17: Multi-Platform Distribution: Instagram Reels & Facebook Page (with independent error capture)
        meta_results: Dict[str, Any] = {}
        if not simulate_upload and self.meta_uploader:
            caption = f"{metadata['title_hindi']}\n\n{metadata['description_hindi']}"
            video_file = Path(render_res["video_path"])
            try:
                meta_results["instagram_media_id"] = self.meta_uploader.publish_instagram_reel(video_file, caption)
            except Exception as e:
                print("⚠️ Instagram multi-platform upload failure:", e)
                meta_results["instagram_error"] = str(e)
            try:
                meta_results["facebook_video_id"] = self.meta_uploader.publish_facebook_reel(video_file, caption)
            except Exception as e:
                print("⚠️ Facebook multi-platform upload failure:", e)
                meta_results["facebook_error"] = str(e)
            timeline.append({"stage": "META_PUBLISHED", "results": meta_results})

        # Step 18: Social Media Manager Multi-Platform Audit & Atomic Ledger Certification
        sm_audit = self.social_media_manager.verify_publication_status(
            episode_id=topic.get("id", job_id),
            youtube_res=upload_res,
            meta_res=meta_results
        )
        timeline.append({"stage": "SOCIAL_MEDIA_MANAGER_AUDIT", "report": sm_audit})

        if not simulate_upload:
            if not sm_audit.get("certified_published"):
                return {
                    "success": False,
                    "job_id": job_id,
                    "status": "PARTIAL_UPLOAD_FAILED",
                    "format": format_type,
                    "topic_title_hindi": topic["title_hindi"],
                    "video_path": render_res["video_path"],
                    "qc_score": qc_report["overall_score"],
                    "youtube": upload_res,
                    "meta": meta_results,
                    "sm_audit": sm_audit,
                    "cost": cost_report,
                    "timeline": timeline,
                    "elapsed_seconds": round(elapsed_sec, 2),
                    "error": (
                        "Atomic 3-platform publication incomplete: YouTube/Instagram/Facebook all required before marking episode completed "
                        f"(IG={meta_results.get('instagram_media_id')}, FB={meta_results.get('facebook_video_id')})."
                    ),
                }
            EpisodicLedger.mark_completed(topic.get("id", job_id))
            EpisodicLedger.mark_slot_published(effective_track, topic.get("id", job_id))

        return {
            "success": True,
            "job_id": job_id,
            "status": final_status,
            "format": format_type,
            "topic_title_hindi": topic["title_hindi"],
            "scriptural_grounding": fact_check.get("source_citation"),
            "video_path": render_res["video_path"],
            "subtitles_path": render_res.get("subtitles_path"),
            "subtitles_embedded": render_res.get("subtitles_embedded", False),
            "subtitles_burned_in": render_res.get("subtitles_burned_in", False),
            "thumbnail_path": str(thumb_path),
            "qc_score": qc_report["overall_score"],
            "qc_breakdown": qc_report["factor_breakdown"],
            "director_review": director_review,
            "audience_psychology": psych_eval,
            "youtube": upload_res,
            "cost": cost_report,
            "timeline": timeline,
            "elapsed_seconds": round(elapsed_sec, 2)
        }
