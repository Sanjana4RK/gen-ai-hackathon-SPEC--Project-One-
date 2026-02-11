"""
Progress Router – Handles dashboard data routing and progress updates.
"""

from backend.app.services.tracker_engine import ProgressTracker, get_dashboard_insights, get_ai_next_steps


def build_dashboard_html(tracker: ProgressTracker) -> str:
    """
    Build an HTML dashboard from tracker data.
    Returns HTML string for Gradio HTML component.
    """
    data = tracker.get_dashboard_data()
    
    career_score = data.get("career_readiness_score", 0)
    resume_score = data.get("resume_score", 0)
    schemes_count = data.get("eligible_schemes_count", 0)
    modules = data.get("modules_explored", [])
    completed_tasks = data.get("completed_tasks", [])
    pending_tasks = data.get("pending_tasks", [])
    skill_progress = data.get("skill_progress", {})
    next_steps = data.get("ai_next_steps", [])
    
    # Color coding for scores
    def score_color(score):
        if score >= 75:
            return "#22c55e"
        elif score >= 50:
            return "#f59e0b"
        else:
            return "#ef4444"
    
    # Build skill bars HTML
    skill_bars = ""
    for skill, data_s in list(skill_progress.items())[:5]:
        pct = data_s.get("percentage", 0)
        level = data_s.get("level", "")
        skill_bars += f"""
        <div style="margin-bottom:8px;">
            <div style="display:flex;justify-content:space-between;margin-bottom:3px;">
                <span style="font-size:13px;color:#e2e8f0;">{skill}</span>
                <span style="font-size:12px;color:#94a3b8;">{level} — {pct}%</span>
            </div>
            <div style="background:#334155;border-radius:4px;height:8px;">
                <div style="background:linear-gradient(90deg,#6366f1,#8b5cf6);width:{pct}%;height:8px;border-radius:4px;"></div>
            </div>
        </div>
        """
    
    if not skill_bars:
        skill_bars = '<p style="color:#64748b;font-size:13px;">No skills tracked yet. Use Skill Analyzer to start.</p>'
    
    # Build scheme list
    schemes_html = ""
    for scheme in data.get("eligible_schemes", [])[:4]:
        priority_color = "#ef4444" if scheme.get("priority") == "High" else "#f59e0b"
        schemes_html += f"""
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;">
            <span style="color:{priority_color};font-size:10px;">●</span>
            <span style="font-size:13px;color:#e2e8f0;">{scheme.get('name','')}</span>
        </div>
        """
    if not schemes_html:
        schemes_html = '<p style="color:#64748b;font-size:13px;">Run Scheme Finder to discover eligible schemes.</p>'
    
    # Build next steps
    steps_html = ""
    for i, step in enumerate(next_steps[:5], 1):
        steps_html += f'<li style="color:#cbd5e1;font-size:13px;margin-bottom:6px;">{step}</li>'
    if not steps_html:
        steps_html = '<li style="color:#64748b;font-size:13px;">Complete more modules to get AI recommendations.</li>'
    
    modules_pct = round((len(modules) / 10) * 100)
    
    html = f"""
    <div style="font-family:'Segoe UI',sans-serif;background:#0f172a;padding:20px;border-radius:12px;color:#e2e8f0;">
        <h2 style="color:#818cf8;margin:0 0 20px;font-size:20px;letter-spacing:0.5px;">
            📊 Your Learning Dashboard
        </h2>
        
        <!-- Score Cards Row -->
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:20px;">
            <div style="background:#1e293b;border-radius:10px;padding:16px;text-align:center;border:1px solid #334155;">
                <div style="font-size:28px;font-weight:700;color:{score_color(career_score)};">{career_score}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">Career Readiness</div>
                <div style="font-size:10px;color:#64748b;">/100</div>
            </div>
            <div style="background:#1e293b;border-radius:10px;padding:16px;text-align:center;border:1px solid #334155;">
                <div style="font-size:28px;font-weight:700;color:{score_color(resume_score)};">{resume_score}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">Resume Score</div>
                <div style="font-size:10px;color:#64748b;">/100</div>
            </div>
            <div style="background:#1e293b;border-radius:10px;padding:16px;text-align:center;border:1px solid #334155;">
                <div style="font-size:28px;font-weight:700;color:#22c55e;">{schemes_count}</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">Eligible Schemes</div>
                <div style="font-size:10px;color:#64748b;">Found</div>
            </div>
            <div style="background:#1e293b;border-radius:10px;padding:16px;text-align:center;border:1px solid #334155;">
                <div style="font-size:28px;font-weight:700;color:#f59e0b;">{len(modules)}/10</div>
                <div style="font-size:11px;color:#94a3b8;margin-top:4px;">Modules Done</div>
                <div style="font-size:10px;color:#64748b;">{modules_pct}%</div>
            </div>
        </div>
        
        <!-- Two Column Layout -->
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px;">
            <!-- Skill Progress -->
            <div style="background:#1e293b;border-radius:10px;padding:16px;border:1px solid #334155;">
                <h3 style="color:#a78bfa;font-size:14px;margin:0 0 12px;">🛠️ Skill Progress</h3>
                {skill_bars}
            </div>
            
            <!-- Eligible Schemes -->
            <div style="background:#1e293b;border-radius:10px;padding:16px;border:1px solid #334155;">
                <h3 style="color:#34d399;font-size:14px;margin:0 0 12px;">🏛️ Eligible Schemes</h3>
                {schemes_html}
            </div>
        </div>
        
        <!-- AI Next Steps -->
        <div style="background:#1e293b;border-radius:10px;padding:16px;border:1px solid #334155;">
            <h3 style="color:#fb923c;font-size:14px;margin:0 0 12px;">🚀 AI Recommended Next Steps</h3>
            <ol style="margin:0;padding-left:20px;">
                {steps_html}
            </ol>
        </div>
        
        <div style="margin-top:12px;padding-top:12px;border-top:1px solid #1e293b;font-size:11px;color:#475569;text-align:center;">
            Last updated: {data.get('last_updated', 'Not yet updated')} • Use the chatbot to update your progress
        </div>
    </div>
    """
    return html


def update_tracker_from_ai_response(tracker: ProgressTracker, module: str, ai_response: str):
    """
    Parse AI response and auto-update tracker when relevant data is found.
    This is a lightweight heuristic updater.
    """
    tracker.mark_module_explored(module)
    
    # Look for score patterns in AI response
    import re
    
    # Career readiness score
    career_match = re.search(r'career readiness[^\d]*(\d+)', ai_response.lower())
    if career_match:
        score = min(100, max(0, int(career_match.group(1))))
        tracker.update_career_score(score)
    
    # Resume score
    resume_match = re.search(r'resume score[^\d]*(\d+)', ai_response.lower())
    if resume_match:
        score = min(100, max(0, int(resume_match.group(1))))
        tracker.update_resume_score(score)
