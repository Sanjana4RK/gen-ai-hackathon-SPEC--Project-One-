# 🎓 VidyaGuide AI Agent
### Career Planning & Resume Mentor — Powered by Grok AI

> *Your AI guide from self-discovery to industry readiness*

---

## 🎯 What Is VidyaGuide?

VidyaGuide is a comprehensive AI-powered platform designed specifically for Indian students and professionals who face:

- ❓ **Career confusion** — "Which career is right for me?"
- 📚 **Skill mismatch** — "What skills do I actually need?"
- 📄 **Resume rejections** — "Why am I not getting calls?"
- 🏛️ **Missed opportunities** — "What government schemes apply to me?"
- 😰 **Career anxiety** — "Did I choose the wrong path?"

The platform solves all of these with one intelligent AI mentor.

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your API key
cp .env.example .env
# Edit .env and add your GROK_API_KEY

# 3. Run the app
python web/ui.py

# 4. Open browser
# → http://localhost:7860
```

See [QUICK_START.md](QUICK_START.md) for detailed instructions.

---

## 🧩 The 10 Modules

### 1️⃣ Career Decision & Life-Stage Guidance
- Select your life stage: School / College / Graduate / Working Professional
- AI asks personalized questions about interests, strengths, and values
- Generates a **Career Readiness Score (0-100)**
- Recommends top 3 careers with detailed WHY explanations
- Warns about career-interest mismatches

### 2️⃣ Skill Analyzer & Skill Gap Analysis
- Input your current skills
- AI compares with industry-required skills for your target role
- Calculates **Skill Gap Percentage**
- Prioritizes the top 5 skills to learn first

### 3️⃣ Skill Learning Roadmap
- 3-phase roadmap: **Beginner → Intermediate → Advanced**
- Each phase includes: skills to learn, free resources, mini project, success milestone
- Tailored for Indian learners (NPTEL, SWAYAM, free resources)

### 4️⃣ Learning Planner with Mock Tests
- Converts roadmap into **daily & weekly schedules**
- Embedded mock tests at end of each week (5 MCQs + 1 practical task)
- AI evaluates answers and **adapts the plan** based on performance

### 5️⃣ Resume Analyzer & Recruitment Simulation
- Upload resume (.txt) or paste directly
- **ATS-style screening** with compatibility score
- Resume Score (0-100) with section-by-section breakdown
- Missing keywords, rejection reasons, improvement suggestions
- Verdict: "LIKELY SHORTLISTED / REJECTED / BORDERLINE"

### 6️⃣ Resume Identity Checker
- Detects **mixed career signals** in your resume
- Rates Identity Clarity: CLEAR / CONFUSED / VERY CONFUSED
- Suggests specific fixes: what to remove, emphasize, and reframe
- Before vs. After comparison for resume summary

### 7️⃣ Career Confusion & Anxiety Support
- Empathetic, non-judgmental AI responses
- Validates feelings before introducing logic
- Uses real Indian career success examples
- Ends with 1 concrete action you can take TODAY

### 8️⃣ Education vs Industry Gap Analyzer
- Compares your education with actual job market needs
- Identifies specific mismatches with examples
- Suggests 3 alternative careers matching your education
- Provides step-by-step transition plan

### 9️⃣ Indian Government Scheme Awareness
- **Dynamically reasons** about schemes (no hardcoded lists)
- Matches schemes based on age, education, income, category, state
- For each scheme: name, eligibility, benefits, application steps
- Highlights "🚨 MISSED OPPORTUNITY" high-value schemes
- Covers: PMKVY, Mudra Loan, NSP, Stand Up India, state schemes, and more

### 🔟 Learning Progress Tracker & Dashboard
- Live Career Readiness Score
- Skill progress bars
- Resume improvement history
- Eligible government schemes count
- AI-generated personalized next steps

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    web/ui.py (Gradio)                   │
│              10 Module Cards + Chat Interface           │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│              backend/app/main.py (Orchestrator)         │
│          Routes messages to the right engine            │
└──┬─────────────┬──────────────┬──────────────┬──────────┘
   │             │              │              │
┌──▼──┐    ┌────▼────┐   ┌─────▼──┐   ┌──────▼──────┐
│Career│    │  Skill  │   │ Resume │   │   Scheme    │
│Engine│    │ Engine  │   │ Engine │   │   Engine    │
└──┬──┘    └────┬────┘   └─────┬──┘   └──────┬──────┘
   │             │              │              │
┌──▼─────────────▼──────────────▼──────────────▼──────────┐
│           backend/app/services/grok_client.py            │
│              Centralized Grok AI API Layer               │
└─────────────────────────────────────────────────────────┘
                         │
                    xAI Grok API
```

---

## ⚙️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **UI** | Gradio 4.x (Blocks) |
| **Backend** | Python 3.10+ |
| **AI Engine** | xAI Grok (via OpenAI-compatible API) |
| **State Management** | In-memory session state (Gradio State) |
| **Config** | python-dotenv |

---

## 🔑 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GROK_API_KEY` | ✅ Yes | Your xAI Grok API key |
| `GRADIO_PORT` | No | Server port (default: 7860) |
| `GRADIO_SHARE` | No | Enable public share link |

---

## 📝 License

MIT License — Free for educational and personal use.

---

## 🙏 About

VidyaGuide was built to democratize career guidance for Indian students who may not have access to professional career counselors. Every Indian student deserves quality guidance — and AI can help bridge that gap.

*Built with ❤️ using Gradio + Grok AI*
