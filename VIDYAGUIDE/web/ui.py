"""
VidyaGuide AI Agent – Gradio UI (Compatible Version)
Run with: python web/ui.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
_env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
load_dotenv(dotenv_path=_env_path, override=True)

import gradio as gr
from backend.app.main import process_message, get_module_welcome, MODULES
from backend.app.services.tracker_engine import ProgressTracker
from backend.app.routers.progress import build_dashboard_html

MODULE_IDS    = list(MODULES.keys())
MODULE_LABELS = list(MODULES.values())

_tracker = ProgressTracker()

def get_tracker():
    return _tracker

def collect_profile(name, age, life_stage, education, target_career,
                    current_skills, state, category, income):
    p = {
        "name": name, "age": age, "life_stage": life_stage,
        "education": education, "target_career": target_career,
        "current_skills": current_skills, "state": state,
        "category": category, "annual_family_income": income,
    }
    return {k: v for k, v in p.items() if v and str(v).strip()}

def handle_chat(user_message, history, active_module, resume_file,
                name, age, life_stage, education, target_career,
                current_skills, state, category, income):
    if not user_message or not user_message.strip():
        return history, ""
    profile = collect_profile(name, age, life_stage, education, target_career,
                               current_skills, state, category, income)
    resume_text = ""
    if resume_file is not None:
        try:
            path = resume_file.name if hasattr(resume_file, "name") else str(resume_file)
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                resume_text = f.read()[:5000]
        except Exception:
            resume_text = ""
    tracker = get_tracker()
    response, _ = process_message(
        user_message=user_message,
        chat_history=history,
        active_module=active_module,
        user_profile=profile,
        resume_text=resume_text,
        tracker=tracker,
    )
    return history + [[user_message, response]], ""

def activate_module(module_id):
    welcome = get_module_welcome(module_id)
    get_tracker().mark_module_explored(module_id)
    badge = f'<div style="background:rgba(99,102,241,0.12);border:1px solid rgba(99,102,241,0.3);border-radius:6px;color:#a5b4fc;font-size:12px;padding:5px 12px;margin:6px 12px;display:inline-block;">📍 Active: {MODULES.get(module_id, module_id)}</div>'
    return [[None, welcome]], module_id, badge

def do_refresh_dashboard():
    return build_dashboard_html(get_tracker())

def do_ai_insights():
    from backend.app.services.tracker_engine import get_dashboard_insights
    insights = get_dashboard_insights(get_tracker().get_dashboard_data())
    return [[None, insights]]

def clear_chat():
    return [], ""

CSS = """
body,.gradio-container{background:#0a0f1e!important;font-family:'Segoe UI',sans-serif!important}
.vidya-header{background:linear-gradient(135deg,#0f1729,#1a1040,#0f1729);border-bottom:1px solid #1e2d4d;padding:20px;text-align:center}
.vidya-title{font-size:26px;font-weight:700;background:linear-gradient(135deg,#818cf8,#c084fc,#fb7185);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0 0 4px}
.vidya-sub{color:#64748b;font-size:13px;margin:0}
textarea,input[type=text]{background:#1e293b!important;border:1px solid #334155!important;color:#f1f5f9!important;border-radius:8px!important}
label{color:#94a3b8!important;font-size:12px!important}
button.primary{background:linear-gradient(135deg,#6366f1,#8b5cf6)!important;border:none!important;color:#fff!important;border-radius:8px!important}
button.secondary{background:#1e293b!important;border:1px solid #334155!important;color:#94a3b8!important;border-radius:8px!important}
"""

def build_ui():
    with gr.Blocks(css=CSS, title="VidyaGuide AI Agent") as demo:

        gr.HTML("""<div class="vidya-header">
          <div class="vidya-title">🎓 VidyaGuide AI Agent</div>
          <div class="vidya-sub">Career Planning &amp; Resume Mentor — Your AI Guide from Self-Discovery to Industry Readiness</div>
        </div>""")

        gr.HTML('<div style="background:#0f172a;padding:8px 12px 4px;color:#475569;font-size:10px;font-weight:600;letter-spacing:1px;text-transform:uppercase;">Select Module</div>')

        with gr.Row():
            mod_btns = []
            for mid, mlabel in zip(MODULE_IDS, MODULE_LABELS):
                b = gr.Button(mlabel, size="sm")
                mod_btns.append((mid, b))

        badge_html = gr.HTML('<div style="background:rgba(99,102,241,0.12);border:1px solid rgba(99,102,241,0.3);border-radius:6px;color:#a5b4fc;font-size:12px;padding:5px 12px;margin:6px 12px;display:inline-block;">📍 Active: 🎯 Career Decision &amp; Life-Stage Guidance</div>')
        active_mod = gr.State("career_guidance")

        with gr.Row():
            with gr.Column(scale=7):
                chatbot = gr.Chatbot(
                    value=[[None, get_module_welcome("career_guidance")]],
                    height=460,
                    show_label=False,
                )
                with gr.Row():
                    msg_box  = gr.Textbox(placeholder="💬 Type your message here...", show_label=False, lines=2, scale=9)
                    send_btn = gr.Button("Send ➤", variant="primary", scale=1)
                with gr.Row():
                    clear_btn   = gr.Button("🗑️ Clear", variant="secondary", size="sm")
                    resume_file = gr.File(label="📎 Upload Resume (.txt)", file_types=[".txt"], type="file")

            with gr.Column(scale=3):
                with gr.Tabs():
                    with gr.Tab("👤 Profile"):
                        p_name   = gr.Textbox(label="Name",   placeholder="e.g. Priya Sharma")
                        p_age    = gr.Textbox(label="Age",    placeholder="e.g. 21")
                        p_stage  = gr.Dropdown(["School (10th/12th)","College / University","Recent Graduate","Working Professional"], label="Life Stage", value="College / University")
                        p_edu    = gr.Textbox(label="Education",      placeholder="e.g. B.Tech CSE 3rd Year")
                        p_career = gr.Textbox(label="Target Career",  placeholder="e.g. Data Scientist")
                        p_skills = gr.Textbox(label="Current Skills", placeholder="e.g. Python, Excel", lines=2)
                        p_state  = gr.Textbox(label="State",          placeholder="e.g. Maharashtra")
                        p_cat    = gr.Dropdown(["General","OBC","SC","ST","EWS"], label="Category", value="General")
                        p_income = gr.Textbox(label="Annual Family Income", placeholder="e.g. 4.5 LPA")

                    with gr.Tab("📊 Dashboard"):
                        dash_html = gr.HTML("<div style='background:#1e293b;border-radius:10px;padding:20px;color:#64748b;text-align:center;'>Use modules to build your dashboard.</div>")
                        with gr.Row():
                            refresh_btn    = gr.Button("🔄 Refresh",     variant="secondary", size="sm")
                            ai_insight_btn = gr.Button("🤖 AI Insights", variant="primary",   size="sm")

        prof = [p_name, p_age, p_stage, p_edu, p_career, p_skills, p_state, p_cat, p_income]

        send_btn.click(fn=handle_chat, inputs=[msg_box, chatbot, active_mod, resume_file]+prof, outputs=[chatbot, msg_box])
        msg_box.submit(fn=handle_chat, inputs=[msg_box, chatbot, active_mod, resume_file]+prof, outputs=[chatbot, msg_box])
        clear_btn.click(fn=clear_chat, inputs=[], outputs=[chatbot, msg_box])
        send_btn.click(fn=do_refresh_dashboard, inputs=[], outputs=[dash_html])
        refresh_btn.click(fn=do_refresh_dashboard, inputs=[], outputs=[dash_html])
        ai_insight_btn.click(fn=do_ai_insights, inputs=[], outputs=[chatbot])

        for mod_id, btn in mod_btns:
            btn.click(fn=lambda m=mod_id: activate_module(m), inputs=[], outputs=[chatbot, active_mod, badge_html])

    return demo

if __name__ == "__main__":
    print("="*60)
    print("  VidyaGuide AI Agent – Career Planning & Resume Mentor")
    print("="*60)
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  WARNING: GROQ_API_KEY not found! Add it to .env")
    else:
        print(f"✅ GROQ_API_KEY found ({api_key[:8]}...)")
    print("\n🚀 Starting VidyaGuide...")
    print("   → URL: http://localhost:7860")
    print("   → Press Ctrl+C to stop\n")
    demo = build_ui()
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False, inbrowser=True)
