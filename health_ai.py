# health_ai.py
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST  = os.getenv("OLLAMA_HOST",  "http://10.22.39.192:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5vl:latest")
FENCE        = "```"

DISCLAIMER = (
    "\n\n---\n"
    "⚠️ **Medical Disclaimer:** This AI provides general health information only. "
    "It is NOT a substitute for professional medical advice, diagnosis, or treatment. "
    "Always consult a qualified doctor for medical concerns. "
    "If you have a medical emergency, call **108** immediately."
)

# Emergency symptoms that always trigger immediate referral
EMERGENCY_KEYWORDS = [
    "chest pain", "heart attack", "stroke", "can't breathe", "cannot breathe",
    "difficulty breathing", "unconscious", "fainted", "fainting", "seizure",
    "severe bleeding", "blood in vomit", "coughing blood", "suicide",
    "overdose", "poisoning", "electric shock", "drowning"
]


def call_llm(prompt: str, max_tokens: int = 1024) -> str:
    resp = requests.post(
        f"{OLLAMA_HOST}/api/generate",
        json={
            "model":   OLLAMA_MODEL,
            "prompt":  prompt,
            "stream":  False,
            "options": {"temperature": 0.1, "num_predict": max_tokens}
        },
        timeout=120
    )
    resp.raise_for_status()
    return resp.json()["response"].strip()


def parse_json(raw: str):
    if FENCE in raw:
        parts = raw.split(FENCE)
        for part in parts:
            if part.startswith("json"):
                raw = part[4:].strip()
                break
            elif part.strip().startswith("{"):
                raw = part.strip()
                break
    try:
        return json.loads(raw.strip())
    except Exception:
        return None


def check_emergency(symptoms: str) -> bool:
    """Check if symptoms contain emergency keywords."""
    symptoms_lower = symptoms.lower()
    return any(kw in symptoms_lower for kw in EMERGENCY_KEYWORDS)


# ── 1. Symptom analysis ───────────────────────────────────────────────────────

def analyse_symptoms(
    symptoms:   str,
    age:        str = "",
    gender:     str = "",
    duration:   str = "",
    context:    str = ""
) -> dict:
    """
    Analyse symptoms and return structured health information.
    Returns { severity, possible_conditions, red_flags, home_care,
              when_to_see_doctor, questions_to_ask_doctor }
    """
    # Always check for emergencies first
    if check_emergency(symptoms):
        return {
            "severity":             "EMERGENCY",
            "severity_label":       "🚨 Emergency — Call 108 Now",
            "possible_conditions":  ["Potentially life-threatening — professional evaluation required"],
            "red_flags":            ["Symptoms suggest possible emergency situation"],
            "home_care":            ["Do NOT attempt home treatment", "Call 108 or go to nearest emergency room immediately"],
            "when_to_see_doctor":   "NOW — Call 108 immediately",
            "questions_to_ask":     [],
            "disclaimer":           DISCLAIMER
        }

    from medical_kb import search_knowledge
    kb_results = search_knowledge(symptoms, top_k=3)
    kb_context = "\n\n".join(
        f"[{r['topic']}]: {r['content']}" for r in kb_results
    )

    patient_info = ""
    if age:      patient_info += f"Age: {age}\n"
    if gender:   patient_info += f"Gender: {gender}\n"
    if duration: patient_info += f"Duration of symptoms: {duration}\n"
    if context:  patient_info += f"Additional context: {context}\n"

    prompt = (
        "You are a medical information assistant providing general health guidance.\n"
        "IMPORTANT: You do NOT diagnose. You provide possible explanations and guidance only.\n\n"
        f"PATIENT INFORMATION:\n{patient_info}\n"
        f"SYMPTOMS DESCRIBED: {symptoms}\n\n"
        f"RELEVANT MEDICAL KNOWLEDGE:\n{kb_context}\n\n"
        "Analyse the symptoms and respond in EXACT JSON format:\n"
        f"{FENCE}json\n"
        "{\n"
        '  "severity": "Emergency/Urgent/Soon/Monitor",\n'
        '  "severity_label": "emoji + short label",\n'
        '  "severity_explanation": "Why this severity level",\n'
        '  "possible_conditions": [\n'
        '    {"condition": "Name", "likelihood": "Common/Possible/Less likely", "description": "Brief explanation"}\n'
        "  ],\n"
        '  "red_flags": ["Warning sign 1", "Warning sign 2"],\n'
        '  "home_care": ["Step 1", "Step 2"],\n'
        '  "when_to_see_doctor": "Specific guidance",\n'
        '  "questions_to_ask": ["Q1 to ask doctor", "Q2"]\n'
        "}\n"
        f"{FENCE}\n\n"
        "Severity levels:\n"
        "Emergency: life-threatening, call 108 now\n"
        "Urgent: see doctor today or go to urgent care\n"
        "Soon: see doctor within 2-3 days\n"
        "Monitor: can manage at home, see doctor if worsens\n\n"
        "Always list at least 2-3 possible conditions. Never give a single definitive diagnosis."
    )

    raw    = call_llm(prompt, max_tokens=1500)
    result = parse_json(raw)

    if not result:
        result = {
            "severity":           "Soon",
            "severity_label":     "🟡 See Doctor Soon",
            "severity_explanation": "Unable to fully analyse — please consult a doctor",
            "possible_conditions": [{"condition": "Requires medical evaluation",
                                     "likelihood": "Consult doctor",
                                     "description": "Symptoms need professional assessment"}],
            "red_flags":          ["Any worsening of symptoms"],
            "home_care":          ["Rest and stay hydrated", "Monitor symptoms closely"],
            "when_to_see_doctor": "Within 2-3 days or sooner if symptoms worsen",
            "questions_to_ask":   ["What might be causing my symptoms?"]
        }

    result["disclaimer"] = DISCLAIMER
    return result


# ── 2. First aid guide ────────────────────────────────────────────────────────

def get_first_aid(situation: str) -> str:
    """Get step-by-step first aid instructions."""
    from medical_kb import search_knowledge
    kb_results = search_knowledge(situation, top_k=2)
    kb_context = "\n".join(r["content"] for r in kb_results)

    prompt = (
        "You are a first aid instructor.\n"
        "Provide clear, numbered first aid steps for this situation.\n\n"
        f"SITUATION: {situation}\n\n"
        f"RELEVANT KNOWLEDGE:\n{kb_context}\n\n"
        "Provide:\n"
        "1. Immediate steps (numbered list)\n"
        "2. What NOT to do\n"
        "3. When to call 108\n\n"
        "Be clear, simple, and actionable. Someone with no medical training must be able to follow."
    )

    return call_llm(prompt, max_tokens=512) + DISCLAIMER


# ── 3. Health Q&A ─────────────────────────────────────────────────────────────

def answer_health_question(
    question:    str,
    chat_history: list = None
) -> str:
    """Answer general health questions using medical knowledge base."""
    from medical_kb import search_knowledge
    kb_results = search_knowledge(question, top_k=3)
    kb_context = "\n\n".join(
        f"[{r['topic']}]: {r['content']}" for r in kb_results
    ) if kb_results else "No specific knowledge found — providing general guidance."

    history_text = ""
    if chat_history:
        for msg in (chat_history or [])[-4:]:
            role          = "Patient" if msg["role"] == "user" else "Assistant"
            history_text += f"{role}: {msg['content']}\n\n"

    prompt = (
        "You are a helpful health information assistant.\n"
        "Provide accurate, evidence-based health information.\n"
        "Always recommend consulting a doctor for personal medical decisions.\n\n"
        f"MEDICAL KNOWLEDGE:\n{kb_context}\n\n"
        f"{f'CONVERSATION:{chr(10)}{history_text}' if history_text else ''}"
        f"Patient: {question}\n\n"
        "Assistant:"
    )

    return call_llm(prompt, max_tokens=512) + DISCLAIMER


# ── 4. Medication info ────────────────────────────────────────────────────────

def get_medication_info(medication: str) -> str:
    """Provide general information about common medications."""
    prompt = (
        "You are a pharmacist providing general medication information.\n\n"
        f"MEDICATION: {medication}\n\n"
        "Provide general information about:\n"
        "1. What it is commonly used for\n"
        "2. Common adult dosage (general guideline only)\n"
        "3. Common side effects to watch for\n"
        "4. Important warnings or interactions\n"
        "5. When NOT to take it\n\n"
        "IMPORTANT: Emphasise that actual dosage must be as prescribed by doctor. "
        "Do not provide specific dosing advice."
    )

    return call_llm(prompt, max_tokens=512) + DISCLAIMER