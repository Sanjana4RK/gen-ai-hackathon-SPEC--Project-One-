# ⚡ VidyaGuide AI Agent – Quick Start Guide

Get the app running in under 5 minutes.

---

## ✅ Prerequisites

- Python 3.10 or higher
- A Grok API key from [console.x.ai](https://console.x.ai/)
- VS Code (recommended) or any terminal

---

## 🚀 Step-by-Step Setup

### Step 1: Get Your Grok API Key

1. Go to [https://console.x.ai/](https://console.x.ai/)
2. Sign in or create an account
3. Navigate to **API Keys**
4. Create a new key and copy it

---

### Step 2: Set Up the Environment

Open a terminal in the `VIDYAGUIDE/` directory:

```bash
# Create and activate virtual environment (recommended)
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4: Configure Your API Key

```bash
# Copy the example env file
cp .env.example .env
```

Open `.env` in VS Code and replace `your_grok_api_key_here` with your actual key:

```
GROK_API_KEY=xai-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

### Step 5: Run the App

```bash
python web/ui.py
```

That's it! 🎉

Open your browser at: **http://localhost:7860**

---

## 🖥️ Using VidyaGuide

### First Time Setup
1. Fill in **My Profile** panel on the right side
2. Select a **module** from the top grid
3. Start chatting with the AI mentor

### Available Modules

| # | Module | What It Does |
|---|--------|-------------|
| 1 | 🎯 Career Decision | Life-stage career guidance + readiness score |
| 2 | 🔍 Skill Analyzer | Skill gap analysis vs industry requirements |
| 3 | 🗺️ Learning Roadmap | Beginner → Advanced learning path |
| 4 | 📅 Learning Planner | Daily/weekly plan + mock tests |
| 5 | 📄 Resume Analyzer | ATS simulation + resume score |
| 6 | 🪪 Resume Identity | Detect mixed career signals |
| 7 | 💙 Anxiety Support | Career confusion & anxiety help |
| 8 | 🏫 Edu-Industry Gap | Education vs job market analysis |
| 9 | 🏛️ Scheme Finder | Indian government scheme matching |
| 10 | 📊 Dashboard | Progress tracker + AI next steps |

### Resume Upload
- Click the **📎 Upload Resume** button
- Upload a `.txt` file containing your resume text
- The AI will automatically use it for analysis

### Dashboard
- Click **📊 Dashboard** tab on the right
- Click **🔄 Refresh Dashboard** to update scores
- Click **🤖 Get AI Insights** for personalized analysis

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `GROK_API_KEY not found` | Check your `.env` file has the correct key |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| Port 7860 in use | Change `server_port` in `web/ui.py` line at bottom |
| Slow responses | Normal for long analysis — Grok is reasoning deeply |
| `Connection refused` | Make sure you're running from the `VIDYAGUIDE/` directory |

---

## 📁 Project Structure

```
VIDYAGUIDE/
├── backend/
│   └── app/
│       ├── routers/
│       │   ├── progress.py      # Dashboard building
│       │   ├── quiz.py          # Mock test generation
│       │   └── resume.py        # Resume routing
│       ├── services/
│       │   ├── grok_client.py   # Centralized AI client
│       │   ├── career_engine.py # Career guidance AI
│       │   ├── skill_engine.py  # Skill analysis AI
│       │   ├── resume_engine.py # Resume analysis AI
│       │   ├── scheme_engine.py # Govt scheme finder AI
│       │   └── tracker_engine.py# Progress tracking
│       └── main.py              # Central orchestrator
├── web/
│   └── ui.py                    # Gradio UI (entry point)
├── .env.example                 # Environment template
├── requirements.txt             # Python dependencies
├── README.md                    # Full documentation
└── QUICK_START.md               # This file
```

---

## 💡 Tips for Best Results

1. **Fill your profile** before using any module — the AI personalizes based on it
2. **Be specific** when describing your situation — vague inputs = vague advice
3. **Use the Dashboard** regularly to track your progress
4. **Explore all 10 modules** — they work together as a complete career system

---

*VidyaGuide AI Agent — Built with Gradio + Grok AI*
