"""
Tracker Engine – Manages learning progress, career readiness scores,
resume improvement tracking, and AI-recommended next steps dashboard.
"""

import json
from datetime import datetime
from backend.app.services.grok_client import chat, structured_chat

TRACKER_SYSTEM_PROMPT = """
You are VidyaGuide's Progress Intelligence Engine.
You synthesize all user interactions and data to provide a holistic progress view.
You give HONEST assessments — not false encouragement.
You track patterns, identify stagnation, and push users toward action.
You celebrate genuine progress and gently confront procrastination.
"""


class ProgressTracker:
    """In-memory progress tracker for a user session."""
    
    def __init__(self):
        self.data = {
            "career_readiness_score": 0,
            "skill_progress": {},
            "resume_score": 0,
            "resume_improvement_history": [],
            "eligible_schemes_count": 0,
            "eligible_schemes": [],
            "modules_explored": [],
            "sessions": 0,
            "goals": [],
            "completed_tasks": [],
            "pending_tasks": [],
            "last_updated": None,
            "profile": {},
            "ai_next_steps": []
        }
    
    def update_profile(self, profile_updates: dict):
        """Update user profile data."""
        self.data["profile"].update(profile_updates)
        self.data["last_updated"] = datetime.now().isoformat()
    
    def update_career_score(self, score: int, breakdown: dict = None):
        """Update career readiness score."""
        self.data["career_readiness_score"] = score
        if breakdown:
            self.data["career_score_breakdown"] = breakdown
        self.data["last_updated"] = datetime.now().isoformat()
    
    def update_skill_progress(self, skill: str, level: str, percentage: int):
        """Update progress on a specific skill."""
        self.data["skill_progress"][skill] = {
            "level": level,
            "percentage": percentage,
            "updated": datetime.now().isoformat()
        }
    
    def update_resume_score(self, score: int, feedback: str = ""):
        """Update resume score and track improvement."""
        old_score = self.data["resume_score"]
        self.data["resume_score"] = score
        self.data["resume_improvement_history"].append({
            "score": score,
            "improvement": score - old_score,
            "feedback": feedback,
            "timestamp": datetime.now().isoformat()
        })
    
    def add_scheme(self, scheme_name: str, benefit: str, priority: str):
        """Add an eligible government scheme."""
        self.data["eligible_schemes"].append({
            "name": scheme_name,
            "benefit": benefit,
            "priority": priority,
            "applied": False
        })
        self.data["eligible_schemes_count"] = len(self.data["eligible_schemes"])
    
    def mark_module_explored(self, module_name: str):
        """Track which modules the user has explored."""
        if module_name not in self.data["modules_explored"]:
            self.data["modules_explored"].append(module_name)
    
    def add_next_step(self, step: str):
        """Add an AI-recommended next step."""
        if step not in self.data["ai_next_steps"]:
            self.data["ai_next_steps"].append(step)
    
    def complete_task(self, task: str):
        """Mark a task as completed."""
        if task in self.data["pending_tasks"]:
            self.data["pending_tasks"].remove(task)
        self.data["completed_tasks"].append({
            "task": task,
            "completed_at": datetime.now().isoformat()
        })
    
    def get_dashboard_data(self) -> dict:
        """Return all dashboard data."""
        return self.data
    
    def get_summary(self) -> str:
        """Get a text summary of progress."""
        data = self.data
        lines = [
            f"📊 Career Readiness: {data['career_readiness_score']}/100",
            f"📄 Resume Score: {data['resume_score']}/100",
            f"🏛️ Eligible Schemes: {data['eligible_schemes_count']}",
            f"🎯 Modules Explored: {len(data['modules_explored'])}/10",
            f"✅ Completed Tasks: {len(data['completed_tasks'])}",
            f"⏳ Pending Tasks: {len(data['pending_tasks'])}",
        ]
        if data.get("skill_progress"):
            skills_summary = ", ".join([
                f"{k}: {v['percentage']}%" 
                for k, v in list(data["skill_progress"].items())[:3]
            ])
            lines.append(f"🛠️ Skills Tracked: {skills_summary}")
        return "\n".join(lines)


def get_dashboard_insights(tracker_data: dict) -> str:
    """
    Generate AI-powered insights from dashboard data.
    """
    data_str = json.dumps(tracker_data, indent=2, default=str)
    
    messages = [{
        "role": "user",
        "content": f"""
Based on this user's progress data, generate a personalized dashboard report:

{data_str}

Create a DASHBOARD REPORT with:
1. 🎯 Current Status Summary (2-3 sentences, honest assessment)
2. 📈 Progress Highlights (what's going well)
3. ⚠️ Areas Needing Attention (be specific)
4. 🚀 Top 5 AI-Recommended Next Steps (in priority order, very specific)
5. 💪 Motivational Insight (personalized, not generic)
6. 📅 This Week's Focus (1 main goal for the week)

Be specific to their actual data. Mention specific numbers and scores.
"""
    }]
    
    return chat(messages, system_prompt=TRACKER_SYSTEM_PROMPT)


def get_ai_next_steps(profile: dict, career_score: int, resume_score: int, explored_modules: list) -> list[str]:
    """
    Generate personalized AI next steps based on user progress.
    """
    prompt = f"""
Generate 5 specific next steps for this user:

Profile: {json.dumps(profile, default=str)}
Career Readiness Score: {career_score}/100
Resume Score: {resume_score}/100
Modules Explored: {', '.join(explored_modules) if explored_modules else 'None'}

Return JSON:
{{
  "next_steps": [
    {{"step": "...", "reason": "...", "time_required": "...", "priority": "High/Medium/Low"}}
  ]
}}
"""
    result = structured_chat(prompt, system_prompt=TRACKER_SYSTEM_PROMPT)
    steps = result.get("next_steps", [])
    return [f"{s.get('step', '')} ({s.get('time_required', '')})" for s in steps]
