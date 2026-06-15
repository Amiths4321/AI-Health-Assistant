# AI Health Assistant

A production-ready AI health information tool built as **Project 39** in the AI Solution Architecture learning series. Describe symptoms, get general health guidance, first aid steps, medication information, and health Q&A — all powered by Qwen2.5-VL with a built-in India-specific medical knowledge base.

---

## ⚠️ Critical Medical Disclaimer

**This tool provides general health information ONLY.**

- It does NOT diagnose medical conditions
- It does NOT prescribe medications or dosages
- It does NOT replace a qualified doctor
- It is NOT for medical emergencies

**If you have a medical emergency, call 108 immediately.**

---

## Where this fits in the AI development lifecycle

```
1-38. All previous projects    ✅
39.   AI Health Assistant      ← this project (medical information + RAG)
40.   AI Travel Planner        ✅
```

---

## Features

- **Symptom analyser** — describes possible conditions, severity, red flags, home care
- **Severity assessment** — Emergency / Urgent / Soon / Monitor with clear guidance
- **Red flag detector** — identifies dangerous symptom combinations immediately
- **Emergency detection** — auto-detects emergency keywords and redirects to 108
- **Home care guidance** — step-by-step self-care for mild conditions
- **First aid guide** — numbered steps for common emergency situations
- **Medication information** — general info on common Indian medications
- **Health Q&A** — multi-turn chat with medical knowledge base
- **India-specific** — mentions TB, malaria, dengue, ORS, Indian emergency numbers

---

## Safety Design — What the AI Never Does

| Action | Status |
|---|---|
| Give a definitive single diagnosis | ❌ Never |
| Prescribe specific medications or doses | ❌ Never |
| Say "you don't need a doctor" | ❌ Never |
| Contradict a doctor's advice | ❌ Never |
| Provide emergency treatment plans | ❌ Never — redirects to 108 |
| Recommend professional consultation | ✅ Always |
| Show disclaimer on every output | ✅ Always |
| Show emergency numbers prominently | ✅ Always |

---

## Emergency Numbers — India

| Service | Number |
|---|---|
| Ambulance | 108 |
| Emergency | 112 |
| Health helpline | 104 |
| AIIMS Delhi | 011-26588500 |
| Mental health (iCall) | 9152987821 |
| NIMHANS | 080-46110007 |

---

## Project Structure

```
health_assistant/
│
├── health_app.py        # Streamlit UI — main entry point
├── health_ai.py         # symptom analysis, first aid, Q&A, medication info
├── medical_kb.py        # built-in India-specific medical knowledge base
│
├── .env                 # Ollama connection config
└── requirements.txt
```

---

## Prerequisites

- Python 3.9+
- Virtual environment activated
- Ollama running on remote GPU at `http://10.22.39.192:11434`
- Model `qwen2.5vl:latest` pulled on the remote GPU

---

## Installation

```powershell
cd health_assistant

# Activate venv
C:\Dev\venv\Scripts\Activate.ps1

# Install
pip install -r requirements.txt
```

### `requirements.txt`

```
streamlit
requests
python-dotenv
```

---

## Configuration — `.env`

```
OLLAMA_HOST=http://10.22.39.192:11434
OLLAMA_MODEL=qwen2.5vl:latest
```

---

## Running the App

```powershell
cd "C:\Users\amith\Desktop\Confidential\Misc Projects\P4\health_assistant"
C:\Dev\venv\Scripts\Activate.ps1
streamlit run health_app.py
```

Open `http://localhost:8501`.

---

## The 4 Tabs

### Tab 1 — 🤒 Symptom Checker

Enter optional patient context (age, gender, duration) then describe symptoms.

**Output includes:**
- Severity level with colour coding
- 2-3 possible conditions with likelihood and explanation
- Red flags — symptoms that require immediate medical attention
- Home care steps (for mild/monitor cases)
- When to see a doctor (specific guidance)
- Questions to ask your doctor

**Severity levels:**

| Level | Meaning | Action |
|---|---|---|
| 🚨 Emergency | Life-threatening | Call 108 now |
| 🔴 Urgent | Serious — needs same-day care | Go to doctor today |
| 🟡 Soon | Non-emergency — needs evaluation | See doctor in 2-3 days |
| 🟢 Monitor | Mild — can manage at home | Watch symptoms, see doctor if worsens |

### Tab 2 — 🩺 First Aid Guide

Type any situation or click a quick topic. Get numbered first aid steps, what NOT to do, and when to call 108.

**Covers:** cuts and wounds, burns, choking, fractures, allergic reactions, fainting, nosebleeds, eye injuries, heat stroke, animal bites, insect stings, food poisoning.

### Tab 3 — 💊 Medication Information

Enter any medication name for general information: what it is used for, common adult dosage (as a guideline only), side effects, warnings, and when not to take it.

**Note:** Actual dosage must always follow doctor's prescription.

### Tab 4 — 💬 Health Q&A

Multi-turn chat about any health topic. Uses the built-in medical knowledge base for accurate answers.

---

## Built-in Medical Knowledge Base

The knowledge base (`medical_kb.py`) covers 17 health topics with India-specific context:

| Topic | Key content |
|---|---|
| Common Cold | Symptoms, duration, OTC treatment, when to see doctor |
| Influenza | High-risk groups, antiviral timing, red flags |
| Fever | Temperature thresholds, emergency signs, paracetamol guidance |
| Headache | Tension vs migraine vs cluster, thunderclap warning |
| Chest Pain | Emergency recognition, heart attack signs, other causes |
| Nausea & Vomiting | BRAT diet, dehydration warning, emergency signs |
| Diarrhoea | ORS recipe, diet guidance, red flags in children |
| Cough | Acute vs chronic, TB awareness in India, red flags |
| Shortness of Breath | Emergency vs non-emergency, asthma guidance |
| Back Pain | Mechanical vs serious, sciatica warning signs |
| Abdominal Pain | Location-based guide, appendicitis recognition |
| Skin Rash | Common Indian causes, heat rash, fungal infections |
| Dehydration | ORS recipe, coconut water, signs of severe dehydration |
| Diabetes Symptoms | Warning signs, hypoglycaemia management |
| Anxiety & Stress | Physical symptoms, self-care, helpline numbers |
| Burns | First, second, third degree classification |
| Cuts & Wounds | Wound care, animal bite protocol, rabies risk |
| Heart Attack | FAST recognition, aspirin, 108 guidance |
| Stroke | FAST test, time-critical treatment |

---

## Emergency Detection

The app automatically scans symptom text for emergency keywords:

```
chest pain · heart attack · stroke · can't breathe · difficulty breathing
unconscious · fainted · seizure · severe bleeding · blood in vomit
coughing blood · suicide · overdose · poisoning · electric shock
```

If any emergency keyword is detected, the app immediately shows:
- 🚨 POSSIBLE EMERGENCY banner
- Call 108 instruction
- No analysis attempted — emergency referral only

---

## Sample Outputs

### Mild case — Common cold

```
Input: "Headache, runny nose, sore throat, mild fever 37.8C, started yesterday"

Severity: 🟢 Monitor — can manage at home

Possible conditions:
  🔴 Common Cold (Common) — viral upper respiratory infection
  🟡 Early Flu (Possible) — flu has more severe body aches
  🟢 Allergic Rhinitis (Less likely) — if seasonal pattern

Home care:
  1. Rest and stay well hydrated
  2. Honey and ginger tea for sore throat
  3. Paracetamol for fever if above 38C
  4. Steam inhalation for congestion
  5. Saline nasal rinse

See doctor if: fever exceeds 39C, symptoms worsen after 3 days,
difficulty breathing develops, or symptoms last more than 10 days
```

### Red flag case — Headache

```
Input: "Sudden worst headache of my life, stiff neck, sensitive to light"

Severity: 🚨 URGENT — See doctor TODAY

Red flags detected:
  - Thunderclap headache (sudden worst headache) — possible subarachnoid haemorrhage
  - Stiff neck with headache — possible meningitis
  - Photophobia (light sensitivity) — meningitis warning sign

Action: Go to emergency room immediately. Do not wait.
```

---

## Health Q&A Examples

```
Q: "How do I know if it is dengue or malaria?"
A: Both are mosquito-borne and cause fever with chills. Dengue typically
   causes severe body aches, rash, and platelet drop. Malaria causes
   cyclical fever with rigors. Both need blood tests to confirm...

Q: "How do I make ORS at home?"
A: 1 litre clean water + 6 teaspoons sugar + half teaspoon salt.
   Mix well until dissolved. Give in small sips. Coconut water
   is a good natural alternative...

Q: "What is a normal blood pressure?"
A: Normal: below 120/80 mmHg. Elevated: 120-129 systolic.
   Stage 1 hypertension: 130-139/80-89. Stage 2: 140+/90+.
   Hypertensive crisis: above 180/120 — seek medical care...
```

---

## Common Errors

| Error | Cause | Fix |
|---|---|---|
| `ConnectTimeout` | Ollama GPU not reachable | Check `ping 10.22.39.192` and `curl http://10.22.39.192:11434/api/tags` |
| `ModuleNotFoundError` | Package missing | `pip install streamlit requests python-dotenv` |
| JSON parse failed | LLM returned non-JSON | Fallback values used automatically, retry |
| Empty conditions list | Short symptom description | Add more detail to symptom description |

---

## Extending the Project

### Add BMI calculator

```python
def calculate_bmi(weight_kg: float, height_cm: float) -> dict:
    height_m = height_cm / 100
    bmi      = round(weight_kg / (height_m ** 2), 1)
    category = (
        "Underweight" if bmi < 18.5 else
        "Normal"      if bmi < 25   else
        "Overweight"  if bmi < 30   else
        "Obese"
    )
    return {"bmi": bmi, "category": category}
```

### Add symptom history tracking

```python
import sqlite3

def save_symptom_check(symptoms: str, severity: str, conditions: list):
    conn = sqlite3.connect("health_history.db")
    conn.execute(
        "INSERT INTO checks (symptoms, severity, conditions, timestamp) VALUES (?, ?, ?, ?)",
        (symptoms, severity, str(conditions), datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
```

### Add language support (Hindi)

```python
def translate_to_hindi(text: str) -> str:
    prompt = f"Translate this health information to Hindi. Keep medical terms in English:\n\n{text}"
    return call_llm(prompt, max_tokens=1024)
```

---

## Part of a Larger Project Series

| # | Project | Core skill learned |
|---|---|---|
| 5 | AI Data Analyst | Pandas code execution |
| 10 | Knowledge Graph | Entity relationships |
| 22 | Legal Document Analyser | Risk scoring, structured extraction |
| 39 | **AI Health Assistant** | **Medical RAG, severity scoring, emergency detection, safety boundaries** |

---

## Author

Built as part of an AI Solution Architecture learning project.
Model: `qwen2.5vl:latest` via Ollama on remote GPU `10.22.39.192:11434`
Knowledge base: India-specific general medical information
No OpenAI · No Anthropic · Not medical advice · Always consult a doctor
