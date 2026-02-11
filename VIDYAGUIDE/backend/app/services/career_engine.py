"""
Career Engine – Handles career decision guidance, life-stage analysis,
career readiness scoring, and career confusion/anxiety support.
"""

from backend.app.services.grok_client import chat, structured_chat

CAREER_SYSTEM_PROMPT = """
You are VidyaGuide, a compassionate and brilliant Indian career mentor.
You guide students and professionals from self-discovery to career clarity.
You speak simply, logically, and empathetically.
You NEVER give vague answers. You always reason step-by-step.
You understand Indian education system, job market, and cultural context.
When computing scores, always explain WHY.
Format your responses clearly with sections, emojis where helpful, and actionable steps.
"""


def get_career_guidance(history: list[dict], user_message: str, user_profile: dict) -> str:
    """
    Core career guidance function. Adapts based on user life stage and profile.
    
    Args:
        history: Conversation history
        user_message: Current user input
        user_profile: Dict containing life_stage, interests, background, etc.
    
    Returns:
        AI mentor response
    """
    profile_context = ""
    if user_profile:
        profile_context = f"\n\n[User Profile]\n{_format_profile(user_profile)}\n"

    system = CAREER_SYSTEM_PROMPT + profile_context + """
    
Module: Career Decision & Life-Stage Guidance
Your job:
1. If life stage not known, ask first.
2. Ask 3-5 targeted questions about interests, strengths, values.
3. Generate a Career Readiness Score (0-100) when enough info is gathered.
4. Recommend top 3 career paths with detailed WHY explanation.
5. Warn about mismatches between interests and career realities.
6. Be like a trusted mentor, not a chatbot.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_career_readiness_score(profile: dict) -> dict:
    """
    Compute a Career Readiness Score based on user profile.
    Returns structured JSON with score, breakdown, and recommendations.
    """
    prompt = f"""
Based on this student profile, compute a Career Readiness Score:

Profile:
{_format_profile(profile)}

Return JSON with exactly this structure:
{{
  "overall_score": <0-100>,
  "breakdown": {{
    "self_awareness": <0-25>,
    "skill_alignment": <0-25>,
    "market_awareness": <0-25>,
    "action_readiness": <0-25>
  }},
  "top_careers": [
    {{"career": "...", "fit_score": <0-100>, "reason": "..."}}
  ],
  "strengths": ["..."],
  "gaps": ["..."],
  "next_steps": ["..."]
}}
"""
    return structured_chat(prompt, system_prompt=CAREER_SYSTEM_PROMPT)


def get_anxiety_support(history: list[dict], user_message: str) -> str:
    """
    Empathetic support for career confusion and anxiety.
    """
    system = CAREER_SYSTEM_PROMPT + """
    
Module: Career Confusion & Anxiety Support
You are now an empathetic counselor.
- Validate the user's feelings first.
- Then gently introduce logic and clarity.
- Show alternative paths they haven't considered.
- Use real Indian examples (IIT dropouts who succeeded, career switches that worked).
- End with 1 concrete actionable step they can take TODAY.
- Never dismiss their fears. Never be preachy.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_education_vs_industry_gap(history: list[dict], user_message: str, profile: dict) -> str:
    """
    Analyzes the gap between a user's education and industry requirements.
    """
    profile_context = _format_profile(profile) if profile else "No profile yet."
    
    system = CAREER_SYSTEM_PROMPT + f"""
    
Module: Education vs Industry Gap Analyzer
User Profile: {profile_context}

Your job:
1. Ask about their degree/course and target industry if not known.
2. Compare what their education provides vs what the industry needs.
3. Clearly list MISMATCHES with examples.
4. Suggest 3 alternative careers that better match their education.
5. Provide a step-by-step TRANSITION plan.
6. Be honest but encouraging.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def _format_profile(profile: dict) -> str:
    """Format user profile dict into readable string."""
    if not profile:
        return "No profile data yet."
    lines = []
    for key, value in profile.items():
        if value:
            lines.append(f"  - {key.replace('_', ' ').title()}: {value}")
    return "\n".join(lines) if lines else "No profile data yet."
