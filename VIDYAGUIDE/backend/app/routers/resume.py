"""
Resume Router – Handles resume upload processing and routing
to the appropriate resume analysis functions.
"""

import re
from backend.app.services.resume_engine import (
    analyze_resume,
    get_resume_score_structured,
    check_resume_identity,
    get_resume_keywords
)


def process_resume_upload(file_path: str) -> str:
    """
    Extract text from an uploaded resume file.
    Supports .txt files and raw text.
    
    Args:
        file_path: Path to the uploaded file
    
    Returns:
        Extracted text content
    """
    if not file_path:
        return ""
    
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        return clean_resume_text(content)
    except Exception as e:
        return f"Error reading file: {str(e)}"


def clean_resume_text(text: str) -> str:
    """Clean and normalize resume text for analysis."""
    if not text:
        return ""
    
    # Remove excessive whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    text = text.strip()
    
    # Limit to reasonable length for API
    max_chars = 5000
    if len(text) > max_chars:
        text = text[:max_chars] + "\n[... Resume truncated for analysis ...]"
    
    return text


def route_resume_action(
    action: str,
    history: list,
    user_message: str,
    resume_text: str,
    target_role: str = "",
    profile: dict = None
) -> str:
    """
    Route resume-related requests to the appropriate engine function.
    
    Actions: 'analyze', 'identity_check', 'keywords', 'score'
    """
    profile = profile or {}
    
    if action == "analyze":
        return analyze_resume(history, user_message, resume_text, target_role)
    
    elif action == "identity_check":
        return check_resume_identity(history, user_message, resume_text)
    
    elif action == "keywords":
        industry = profile.get("industry", "IT")
        role = target_role or profile.get("target_role", "Software Engineer")
        keywords = get_resume_keywords(role, industry)
        if keywords:
            return f"""
🔑 **Top ATS Keywords for {role} ({industry} Industry)**

Here are the essential keywords your resume should contain:

{chr(10).join(f'• {kw}' for kw in keywords[:25])}

**Pro Tips:**
- Use these keywords naturally in your experience descriptions
- Don't just list them — show HOW you used them
- Match the exact phrasing from job descriptions
- Include both acronyms AND full forms (e.g., "ML" AND "Machine Learning")

Would you like me to check your resume against these keywords?
"""
        else:
            return "Unable to fetch keywords. Please try again."
    
    elif action == "score":
        if resume_text and target_role:
            result = get_resume_score_structured(resume_text, target_role)
            return _format_score_result(result)
        else:
            return analyze_resume(history, user_message, resume_text, target_role)
    
    else:
        return analyze_resume(history, user_message, resume_text, target_role)


def _format_score_result(result: dict) -> str:
    """Format structured score result into readable output."""
    if "error" in result:
        return f"Analysis error: {result['error']}"
    
    score = result.get("overall_score", 0)
    ats = result.get("ats_compatibility", 0)
    verdict = result.get("verdict", "UNKNOWN")
    
    # Score emoji
    if score >= 80:
        score_emoji = "🟢"
    elif score >= 60:
        score_emoji = "🟡"
    else:
        score_emoji = "🔴"
    
    sections = result.get("sections", {})
    section_lines = []
    for section, data in sections.items():
        section_lines.append(f"  • {section.title()}: {data.get('score', 0)} pts — {data.get('feedback', '')}")
    
    missing = result.get("missing_keywords", [])
    risks = result.get("rejection_risks", [])
    improvements = result.get("top_improvements", [])
    
    return f"""
{score_emoji} **Resume Score: {score}/100** | ATS Compatibility: {ats}/100

**📊 Section Breakdown:**
{chr(10).join(section_lines)}

**🔑 Missing Keywords:**
{chr(10).join(f'• {k}' for k in missing[:8]) if missing else '• None identified'}

**⚠️ Rejection Risks:**
{chr(10).join(f'• {r}' for r in risks[:5]) if risks else '• None critical'}

**💡 Top Improvements:**
{chr(10).join(f'{i+1}. {imp}' for i, imp in enumerate(improvements[:5]))}

**🎯 Verdict: {verdict}**
"""
