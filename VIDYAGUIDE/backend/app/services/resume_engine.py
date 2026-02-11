"""
Resume Engine – Handles resume analysis, ATS screening, resume scoring,
keyword gap analysis, rejection explanation, and identity checking.
"""

from backend.app.services.grok_client import chat, structured_chat

RESUME_SYSTEM_PROMPT = """
You are VidyaGuide's Resume Intelligence Engine.
You are a senior HR consultant and ATS expert with deep knowledge of Indian recruitment practices.
You give HONEST, SPECIFIC, ACTIONABLE feedback — not generic advice.
You know what Indian IT, finance, consulting, and startup recruiters look for.
You explain rejection reasons with empathy but without sugar-coating.
"""


def analyze_resume(history: list[dict], user_message: str, resume_text: str, target_role: str = "") -> str:
    """
    Full resume analysis with ATS simulation, scoring, and feedback.
    """
    resume_context = f"\n\n[Uploaded Resume]\n{resume_text[:3000]}\n" if resume_text else "\n[No resume uploaded yet]\n"
    role_context = f"Target Role: {target_role}" if target_role else "Target Role: Not specified (ask the user)"
    
    system = RESUME_SYSTEM_PROMPT + resume_context + f"""
    
Module: Resume Analyzer & Recruitment Simulation
{role_context}

Your job:
1. If no resume text provided, ask user to paste their resume text.
2. Perform ATS-style analysis:
   ✅ Resume Score (0-100)
   📌 ATS Compatibility Score
   🔑 Missing Keywords (for target role)
   ❌ Top 5 Rejection Reasons
   💡 Specific Improvement Suggestions
3. Simulate an HR recruiter's 30-second review.
4. Give section-by-section feedback (Summary, Skills, Experience, Education).
5. Provide a "Revised Bullet Point" example for 2 weak points.
6. End with: "This resume will likely be: SHORTLISTED / REJECTED / BORDERLINE"
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_resume_score_structured(resume_text: str, target_role: str) -> dict:
    """
    Returns structured resume analysis as JSON.
    """
    prompt = f"""
Analyze this resume for the role of {target_role}:

--- RESUME START ---
{resume_text[:3000]}
--- RESUME END ---

Return JSON with exactly this structure:
{{
  "overall_score": <0-100>,
  "ats_compatibility": <0-100>,
  "sections": {{
    "summary": {{"score": <0-20>, "feedback": "..."}},
    "skills": {{"score": <0-20>, "feedback": "..."}},
    "experience": {{"score": <0-30>, "feedback": "..."}},
    "education": {{"score": <0-15>, "feedback": "..."}},
    "formatting": {{"score": <0-15>, "feedback": "..."}}
  }},
  "missing_keywords": ["..."],
  "strengths": ["..."],
  "rejection_risks": ["..."],
  "verdict": "LIKELY SHORTLISTED / LIKELY REJECTED / BORDERLINE",
  "top_improvements": ["..."]
}}
"""
    return structured_chat(prompt, system_prompt=RESUME_SYSTEM_PROMPT)


def check_resume_identity(history: list[dict], user_message: str, resume_text: str) -> str:
    """
    Detect mixed career signals and identity confusion in resume.
    """
    resume_context = f"\n\n[Resume to Analyze]\n{resume_text[:3000]}\n" if resume_text else "\n[No resume provided]\n"
    
    system = RESUME_SYSTEM_PROMPT + resume_context + """
    
Module: Resume Identity Checker

Mixed career signals are FATAL to resume success.
Examples of identity confusion:
- Software dev + Marketing + Teaching all on same resume
- MBA but applying for engineering roles
- Listing unrelated certifications that confuse the recruiter

Your job:
1. Detect ALL mixed signals in the resume.
2. Rate Identity Clarity: CLEAR / CONFUSED / VERY CONFUSED
3. For each mixed signal, explain WHY it hurts.
4. Suggest specific fixes:
   - What to REMOVE
   - What to EMPHASIZE
   - How to REFRAME experience
5. Show a "Before vs After" for the resume headline/summary.
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_resume_keywords(target_role: str, industry: str = "IT") -> list[str]:
    """
    Get essential ATS keywords for a target role and industry.
    """
    prompt = f"""
List the top 30 ATS keywords/phrases for a {target_role} role in the {industry} industry in India.

Return as JSON:
{{
  "role": "...",
  "industry": "...",
  "critical_keywords": ["..."],
  "action_verbs": ["..."],
  "technical_terms": ["..."],
  "soft_skill_terms": ["..."]
}}
"""
    result = structured_chat(prompt, system_prompt=RESUME_SYSTEM_PROMPT)
    all_keywords = []
    for category in ["critical_keywords", "action_verbs", "technical_terms", "soft_skill_terms"]:
        all_keywords.extend(result.get(category, []))
    return all_keywords
