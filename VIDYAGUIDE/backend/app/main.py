"""
VidyaGuide AI Agent – Main Application Entry Point
This module serves as the central orchestrator for all AI engines.
"""

from backend.app.services.career_engine import (
    get_career_guidance,
    get_anxiety_support,
    get_education_vs_industry_gap
)
from backend.app.services.skill_engine import (
    analyze_skills,
    get_learning_roadmap,
    get_learning_plan_with_tests
)
from backend.app.services.resume_engine import analyze_resume, check_resume_identity
from backend.app.services.scheme_engine import get_scheme_recommendations
from backend.app.services.tracker_engine import ProgressTracker, get_dashboard_insights
from backend.app.routers.resume import route_resume_action, process_resume_upload
from backend.app.routers.progress import build_dashboard_html, update_tracker_from_ai_response

# Module IDs and their display names
MODULES = {
    "career_guidance": "🎯 Career Decision & Life-Stage Guidance",
    "skill_analyzer": "🔍 Skill Analyzer & Gap Analysis",
    "learning_roadmap": "🗺️ Skill Learning Roadmap",
    "learning_planner": "📅 Learning Planner with Mock Tests",
    "resume_analyzer": "📄 Resume Analyzer & Recruitment Simulation",
    "resume_identity": "🪪 Resume Identity Checker",
    "anxiety_support": "💙 Career Confusion & Anxiety Support",
    "edu_gap": "🏫 Education vs Industry Gap Analyzer",
    "schemes": "🏛️ Indian Government Scheme Awareness",
    "dashboard": "📊 Learning Progress Tracker & Dashboard",
}


def process_message(
    user_message: str,
    chat_history: list,
    active_module: str,
    user_profile: dict,
    resume_text: str,
    tracker: ProgressTracker
) -> tuple[str, ProgressTracker]:
    """
    Central message processor. Routes user input to the correct AI engine
    based on the active module.

    Args:
        user_message: The user's input text
        chat_history: Full conversation history as list of [user, assistant] pairs
        active_module: Currently active module ID
        user_profile: User's profile data dict
        resume_text: Extracted resume text (if uploaded)
        tracker: Progress tracker instance

    Returns:
        Tuple of (AI response string, updated tracker)
    """
    if not user_message.strip():
        return "Please type a message to get started! 👋", tracker

    # Convert chat history to messages format
    messages = []
    for human, assistant in chat_history[-10:]:  # Last 10 exchanges for context
        if human:
            messages.append({"role": "user", "content": human})
        if assistant:
            messages.append({"role": "assistant", "content": assistant})

    # Route to appropriate engine
    response = ""

    if active_module == "career_guidance":
        response = get_career_guidance(messages, user_message, user_profile)

    elif active_module == "skill_analyzer":
        response = analyze_skills(messages, user_message, user_profile)

    elif active_module == "learning_roadmap":
        response = get_learning_roadmap(messages, user_message, user_profile)

    elif active_module == "learning_planner":
        response = get_learning_plan_with_tests(messages, user_message, user_profile)

    elif active_module == "resume_analyzer":
        target_role = user_profile.get("target_role", "")
        response = route_resume_action(
            "analyze", messages, user_message, resume_text, target_role, user_profile
        )

    elif active_module == "resume_identity":
        response = route_resume_action(
            "identity_check", messages, user_message, resume_text, "", user_profile
        )

    elif active_module == "anxiety_support":
        response = get_anxiety_support(messages, user_message)

    elif active_module == "edu_gap":
        response = get_education_vs_industry_gap(messages, user_message, user_profile)

    elif active_module == "schemes":
        response = get_scheme_recommendations(messages, user_message, user_profile)

    elif active_module == "dashboard":
        if user_message.lower().strip() in ["refresh", "update", "show", "dashboard", "progress"]:
            response = get_dashboard_insights(tracker.get_dashboard_data())
        else:
            response = get_dashboard_insights(tracker.get_dashboard_data())
    else:
        # Default: smart routing based on message content
        response = _smart_route(messages, user_message, user_profile, resume_text)

    # Auto-update tracker
    update_tracker_from_ai_response(tracker, active_module, response)

    return response, tracker


def get_module_welcome(module_id: str) -> str:
    """Return a welcoming intro message when a module is activated."""
    welcomes = {
        "career_guidance": """👋 **Welcome to Career Decision & Life-Stage Guidance!**

I'm here to help you figure out the RIGHT career path — not just what's popular, but what's RIGHT for YOU.

Let's start simple: **Which life stage are you in?**
- 🏫 School (10th / 12th)
- 🎓 College / University
- 🎓 Recent Graduate
- 💼 Working Professional looking to switch

Type your answer and let's begin your career clarity journey!""",

        "skill_analyzer": """🔍 **Welcome to the Skill Analyzer!**

I'll help you understand exactly where you stand vs. where the industry needs you to be.

To start, please tell me:
1. **What's your target career/role?** (e.g., Data Analyst, Full Stack Developer, Product Manager)
2. **List your current skills** — technical AND soft skills (don't be shy, list everything!)

Even if you feel your skills are basic, list them. I'll give you an honest, helpful analysis.""",

        "learning_roadmap": """🗺️ **Welcome to the Skill Learning Roadmap Generator!**

I'll create a personalized Beginner → Intermediate → Advanced roadmap just for you.

Tell me:
- **What skill/career do you want to build toward?**
- **How much time can you dedicate per day?** (30 min / 1 hr / 2+ hrs)

I'll give you a clear, structured path — no fluff, just what works.""",

        "learning_planner": """📅 **Welcome to the Learning Planner with Mock Tests!**

I'll convert your roadmap into a concrete day-by-day plan and test your knowledge as you go.

To create your plan, tell me:
- **What are you learning?** (skill or topic)
- **How many hours per day can you study?**
- **What's your current level?** (Complete beginner / Know basics / Intermediate)

Ready? Let's build your plan! 🚀""",

        "resume_analyzer": """📄 **Welcome to the Resume Analyzer & Recruitment Simulation!**

I'll analyze your resume like a real ATS system and HR recruiter would.

Two ways to start:
1. **Upload your resume** using the file upload button (TXT format)
2. **Paste your resume text** directly in the chat

Also tell me: **What role are you applying for?**

Let's make your resume impossible to reject! 💪""",

        "resume_identity": """🪪 **Welcome to the Resume Identity Checker!**

A confused resume = instant rejection. Many people unknowingly send mixed signals to recruiters.

I'll detect if your resume has a clear, focused identity or if it's accidentally sending conflicting messages.

Please **paste your resume text** or **upload your resume file** to begin.

What role are you targeting?""",

        "anxiety_support": """💙 **Welcome to Career Confusion & Anxiety Support**

This is a safe space. Many students and professionals feel lost, overwhelmed, or uncertain about their career — and that's completely normal.

I'm here to listen, validate, and then gently help you find clarity.

**What's on your mind?** You can:
- Tell me about your career confusion
- Share what's worrying you
- Ask "what if I chose the wrong path?"
- Just vent — I'll help you untangle it""",

        "edu_gap": """🏫 **Welcome to the Education vs Industry Gap Analyzer!**

There's often a wide gap between what colleges teach and what industries actually need. Let's find yours.

Tell me:
- **Your degree / current course**
- **The industry or role you want to enter**

I'll show you the exact mismatches and give you a clear plan to bridge the gap.""",

        "schemes": """🏛️ **Welcome to Indian Government Scheme Awareness!**

Thousands of students and professionals miss out on FREE government support simply because they don't know it exists.

Let me find ALL the schemes you're eligible for.

Please share:
- **Age**
- **Education level** (10th / 12th / UG / PG / etc.)
- **Category** (General / OBC / SC / ST / EWS)
- **State** you live in
- **Annual family income** (approximate)
- **Current status** (Student / Unemployed / Employed / Entrepreneur)

The more you share, the more schemes I can find for you!""",

        "dashboard": """📊 **Welcome to Your Learning Progress Dashboard!**

Here you can see your complete journey at a glance:
- Career Readiness Score
- Resume Score
- Skills Progress
- Eligible Government Schemes
- AI-Recommended Next Steps

Type **"refresh"** to get the latest AI insights on your progress, or just explore your dashboard below!"""
    }
    return welcomes.get(module_id, f"Welcome to {MODULES.get(module_id, 'this module')}! How can I help you today?")


def _smart_route(messages: list, user_message: str, profile: dict, resume_text: str) -> str:
    """Smart routing when no specific module is active."""
    from backend.app.services.grok_client import chat
    
    system = """
You are VidyaGuide, a comprehensive career mentor for Indian students and professionals.
You help with: career guidance, skill analysis, learning roadmaps, resume review,
government schemes, and career anxiety support.
Be helpful, specific, and suggest which module would best help the user.
"""
    return chat(messages + [{"role": "user", "content": user_message}], system_prompt=system)
