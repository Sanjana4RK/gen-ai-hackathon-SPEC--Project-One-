"""
Quiz Router – Handles mock test generation and evaluation logic.
"""

from backend.app.services.grok_client import structured_chat, chat

QUIZ_SYSTEM_PROMPT = """
You are VidyaGuide's Assessment Engine.
You create fair, relevant, industry-standard quiz questions.
You evaluate answers carefully and give detailed explanations.
"""


def generate_mock_test(topic: str, level: str = "Beginner", num_questions: int = 5) -> dict:
    """
    Generate a mock test for a given topic and level.
    
    Returns structured JSON with questions and answers.
    """
    prompt = f"""
Create a mock test for:
Topic: {topic}
Level: {level}
Number of Questions: {num_questions}

Return JSON with exactly this structure:
{{
  "topic": "...",
  "level": "...",
  "questions": [
    {{
      "id": 1,
      "type": "MCQ",
      "question": "...",
      "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
      "correct_answer": "A",
      "explanation": "...",
      "difficulty": "Easy/Medium/Hard"
    }}
  ],
  "practical_task": {{
    "title": "...",
    "description": "...",
    "expected_output": "...",
    "time_minutes": 30
  }},
  "time_limit_minutes": {num_questions * 3}
}}
"""
    return structured_chat(prompt, system_prompt=QUIZ_SYSTEM_PROMPT)


def evaluate_quiz_answers(questions: list, user_answers: dict, topic: str) -> dict:
    """
    Evaluate user's quiz answers and provide feedback.
    
    Args:
        questions: List of question dicts
        user_answers: Dict mapping question_id to user's answer
        topic: Quiz topic
    
    Returns:
        Structured evaluation with score, feedback, and study recommendations
    """
    qa_pairs = []
    for q in questions:
        q_id = str(q.get("id", ""))
        user_ans = user_answers.get(q_id, "Not answered")
        correct = q.get("correct_answer", "")
        is_correct = user_ans.strip().upper() == correct.strip().upper()
        qa_pairs.append({
            "question": q.get("question", ""),
            "user_answer": user_ans,
            "correct_answer": correct,
            "is_correct": is_correct,
            "explanation": q.get("explanation", "")
        })
    
    correct_count = sum(1 for qa in qa_pairs if qa["is_correct"])
    score = round((correct_count / len(questions)) * 100) if questions else 0
    
    prompt = f"""
A student took a quiz on '{topic}' and scored {score}%.

Here are their answers:
{qa_pairs}

Return JSON evaluation:
{{
  "score": {score},
  "grade": "A/B/C/D/F",
  "verdict": "Excellent/Good/Needs Improvement/Needs More Practice",
  "strong_areas": ["..."],
  "weak_areas": ["..."],
  "detailed_feedback": "...",
  "topics_to_revise": ["..."],
  "next_week_focus": "...",
  "encouragement": "..."
}}
"""
    result = structured_chat(prompt, system_prompt=QUIZ_SYSTEM_PROMPT)
    result["score"] = score
    result["correct_count"] = correct_count
    result["total_questions"] = len(questions)
    return result


def get_adaptive_question(topic: str, difficulty: str, previous_performance: str) -> str:
    """
    Generate an adaptive follow-up question based on performance.
    """
    messages = [{
        "role": "user",
        "content": f"""
Generate ONE adaptive question for:
Topic: {topic}
Difficulty to target: {difficulty}
Previous performance: {previous_performance}

Ask a question that tests understanding, not just memorization.
Include the correct answer and a 2-sentence explanation at the end.
Format: 
Q: [question]
A) [option]
B) [option]  
C) [option]
D) [option]
✅ Correct: [letter]
💡 Why: [explanation]
"""
    }]
    return chat(messages, system_prompt=QUIZ_SYSTEM_PROMPT)
