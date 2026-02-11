"""
Scheme Engine – Dynamically reasons about Indian Government Schemes
based on user profile. No hardcoded schemes — AI dynamically identifies
eligible schemes based on age, education, income, career stage, etc.
"""

from backend.app.services.grok_client import chat, structured_chat

SCHEME_SYSTEM_PROMPT = """
You are VidyaGuide's Indian Government Scheme Intelligence Engine.
You have comprehensive knowledge of Central and State government schemes in India
related to education, employment, skill development, entrepreneurship, and social welfare.

You DO NOT hardcode scheme lists. You reason dynamically based on user context.
You know schemes from these categories:
- Skill Development (PMKVY, Skill India, etc.)
- Education (National Scholarship Portal, NSP, fellowships, etc.)
- Entrepreneurship (Startup India, Mudra Loan, Stand Up India, etc.)
- Employment (NREGA, PM Rojgar Protsahan Yojana, etc.)
- Women Empowerment (Mahila Shakti Kendra, etc.)
- SC/ST/OBC schemes
- State-specific schemes

Always explain:
1. Scheme name and official name
2. Eligibility criteria (be specific about age, income, category, education)
3. Key benefits (amount, type of support)
4. How to apply (official portal, documents needed)
5. Application deadline (if applicable) or "Rolling basis"

Be HONEST about eligibility. Don't suggest schemes the user clearly doesn't qualify for.
Always mention if you're uncertain about current status and suggest verifying at official portals.
"""


def get_scheme_recommendations(history: list[dict], user_message: str, profile: dict) -> str:
    """
    Recommend relevant Indian government schemes based on user profile.
    """
    profile_context = _format_profile(profile)
    
    system = SCHEME_SYSTEM_PROMPT + f"""
    
Module: Indian Government Scheme Awareness
User Profile: {profile_context}

Your job:
1. If profile is incomplete, ask targeted questions:
   - Age, education level, category (General/OBC/SC/ST), state, annual family income
   - Current status (student/unemployed/employed/entrepreneur)
2. List ALL relevant schemes in a clear table format.
3. For each scheme:
   📋 Scheme Name
   ✅ Why YOU are eligible
   💰 Benefit you'll get
   🔗 Where to apply
   ⚡ Action to take NOW
4. Highlight "🚨 MISSED OPPORTUNITY" for high-value schemes they haven't applied to.
5. Warn about application deadlines.
6. Suggest user verify at official portals (india.gov.in, scholarships.gov.in, etc.)
"""
    return chat(history + [{"role": "user", "content": user_message}], system_prompt=system)


def get_scheme_analysis_structured(profile: dict) -> dict:
    """
    Returns structured scheme recommendations as JSON.
    """
    profile_str = _format_profile(profile)
    
    prompt = f"""
Based on this profile, recommend relevant Indian government schemes:

Profile:
{profile_str}

Return JSON with exactly this structure:
{{
  "total_eligible_schemes": <number>,
  "schemes": [
    {{
      "name": "...",
      "official_name": "...",
      "category": "Education/Skill/Employment/Entrepreneurship/Social",
      "eligibility_match": "...",
      "key_benefit": "...",
      "benefit_amount": "...",
      "application_portal": "...",
      "documents_needed": ["..."],
      "priority": "High/Medium/Low",
      "missed_opportunity": true/false
    }}
  ],
  "immediate_action_items": ["..."],
  "missed_high_value_schemes": ["..."]
}}
"""
    return structured_chat(prompt, system_prompt=SCHEME_SYSTEM_PROMPT)


def explain_specific_scheme(scheme_name: str, user_profile: dict) -> str:
    """
    Deep dive explanation of a specific government scheme for the user.
    """
    profile_context = _format_profile(user_profile)
    
    messages = [{
        "role": "user",
        "content": f"""
Explain the '{scheme_name}' government scheme in detail for this user:

User Profile:
{profile_context}

Cover:
1. What is this scheme and why it exists
2. Exact eligibility criteria and whether this user qualifies
3. All benefits and amounts
4. Step-by-step application process with links
5. Documents required with their format/details
6. Common mistakes people make while applying
7. Timeline from application to benefit receipt
8. Contact helpline/grievance portal

Be specific to this user's situation.
"""
    }]
    
    return chat(messages, system_prompt=SCHEME_SYSTEM_PROMPT)


def _format_profile(profile: dict) -> str:
    if not profile:
        return "No profile data yet."
    lines = []
    for key, value in profile.items():
        if value:
            lines.append(f"  - {key.replace('_', ' ').title()}: {value}")
    return "\n".join(lines) if lines else "No profile data yet."
