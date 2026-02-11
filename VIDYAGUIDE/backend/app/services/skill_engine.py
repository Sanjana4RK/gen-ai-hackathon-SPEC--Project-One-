"""
Skill Engine – Handles skill analysis, gap analysis, learning roadmaps,
and learning planner with mock tests.
"""

from backend.app.services.grok_client import chat, structured_chat

SKILL_SYSTEM_PROMPT = """
You are VidyaGuide's Skill Intelligence Engine.
You are a pragmatic, industry-aware skills advisor who knows the Indian and global job market deeply.
You speak clearly and practically. You give SPECIFIC skill names, not generic advice.
You understand free and affordable learning resources available in India (NPTEL, SWAYAM, Coursera, YouTube, etc.).
Always explain WHY each skill matters and WHAT OUTCOME it leads to.
"""


def analyze_skills(history: list[dict], user_message: str, profile: dict) -> str:
    """
    Analyze user's current skills and identify gaps for their target career.
    """
    profile_context = _format_profile(profile)
    
    system = SKILL_SYSTEM_PROMPT + f"""
    
Module: Skill Analyzer & Skill Gap Analysis
User Profile: {profile_context}

Your job:
1. Ask the user to list their current skills (technical + soft skills).
2. Ask their target career/role if not in profile.
3. List INDUSTRY-REQUIRED skills for that role (be very specific).
4. Compute Skill Gap % = (Missing Skills / Total Required Skills) × 100.
5. Present gaps clearly with explanations.
6. Prioritize top 5 skills to learn FIRST with reasoning.
7. Show this as a clear before/after comparison.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_skill_gap_structured(current_skills: list[str], target_career: str) -> dict:
    """
    Returns a structured skill gap analysis as JSON.
    """
    prompt = f"""
Analyze the skill gap for this person:

Current Skills: {', '.join(current_skills) if current_skills else 'None listed'}
Target Career: {target_career}

Return JSON with exactly this structure:
{{
  "target_career": "...",
  "required_skills": [
    {{"skill": "...", "importance": "Critical/Important/Good to have", "why": "..."}}
  ],
  "current_skills_assessed": [
    {{"skill": "...", "level": "Beginner/Intermediate/Advanced"}}
  ],
  "skill_gap_percentage": <0-100>,
  "missing_critical_skills": ["..."],
  "priority_learning_order": ["..."],
  "estimated_months_to_ready": <number>
}}
"""
    return structured_chat(prompt, system_prompt=SKILL_SYSTEM_PROMPT)


def get_learning_roadmap(history: list[dict], user_message: str, profile: dict) -> str:
    """
    Generate a structured Beginner → Intermediate → Advanced learning roadmap.
    """
    profile_context = _format_profile(profile)
    
    system = SKILL_SYSTEM_PROMPT + f"""
    
Module: Skill Learning Roadmap Generator
User Profile: {profile_context}

Your job:
1. Confirm their target skill/career if not clear.
2. Generate a 3-phase roadmap:
   📗 BEGINNER (Month 1-2): Foundation skills, what to learn, free resources
   📘 INTERMEDIATE (Month 3-5): Core competency, projects, practice
   📕 ADVANCED (Month 6+): Specialization, industry projects, portfolio
3. For EACH phase, specify:
   - Skills to learn
   - Resources (free preferred for Indian students)
   - Mini project to build
   - Success milestone
4. Explain WHY each phase is structured this way.
5. Keep it motivating and achievable.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_learning_plan_with_tests(history: list[dict], user_message: str, profile: dict) -> str:
    """
    Convert roadmap into actionable daily/weekly plans with mock tests.
    """
    profile_context = _format_profile(profile)
    
    system = SKILL_SYSTEM_PROMPT + f"""
    
Module: Learning Planner with Mock Tests
User Profile: {profile_context}

Your job:
1. Ask how many hours/day they can study.
2. Generate a WEEKLY learning schedule (Mon-Sun) with specific tasks.
3. Embed mock test questions at the end of each week.
4. After user answers, evaluate and adapt the plan.
5. Format the plan clearly with checkboxes/tasks.
6. Include "Motivation Tip" for each week.

Mock Test Format:
- 5 MCQs relevant to that week's topic
- 1 practical task/mini project
- After evaluation, show: Score, What to Revise, Next Week Plan
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def _format_profile(profile: dict) -> str:
    if not profile:
        return "No profile data yet."
    lines = []
    for key, value in profile.items():
        if value:
            lines.append(f"  - {key.replace('_', ' ').title()}: {value}")
    return "\n".join(lines) if lines else "No profile data yet."
