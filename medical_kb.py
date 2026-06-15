# medical_kb.py
# Built-in medical knowledge for RAG
# Sources: general medical knowledge for informational purposes only

MEDICAL_KNOWLEDGE = [
    # ── Common cold and flu ────────────────────────────────────────────────────
    {
        "topic": "Common Cold",
        "content": (
            "Common cold is a viral infection of the upper respiratory tract. "
            "Symptoms include runny nose, sore throat, cough, sneezing, mild fever (below 38.5C), "
            "and general fatigue. It typically lasts 7-10 days. "
            "Treatment is symptomatic: rest, fluids, honey for cough, saline nasal rinse. "
            "OTC options: paracetamol for fever and pain, antihistamines for runny nose. "
            "See a doctor if fever exceeds 39C, symptoms last more than 10 days, "
            "or difficulty breathing develops. Antibiotics do not help viral infections."
        )
    },
    {
        "topic": "Influenza (Flu)",
        "content": (
            "Influenza is a viral infection more severe than common cold. "
            "Symptoms: sudden high fever (38-40C), severe body aches, headache, "
            "extreme fatigue, dry cough, chills. Onset is sudden. "
            "High-risk groups: elderly, children under 5, pregnant women, immunocompromised. "
            "See doctor immediately if breathing difficulty, persistent chest pain, "
            "confusion, or severe vomiting. Rest and fluids essential. "
            "Antiviral medications (oseltamivir) most effective within 48 hours of symptom onset."
        )
    },
    # ── Fever ──────────────────────────────────────────────────────────────────
    {
        "topic": "Fever",
        "content": (
            "Fever is body temperature above 37.5C (99.5F) or 38C (100.4F) orally. "
            "Mild fever (37.5-38.5C): rest, fluids, light clothing, paracetamol if uncomfortable. "
            "Moderate fever (38.5-39.5C): paracetamol or ibuprofen, tepid sponging, doctor if persists 3 days. "
            "High fever (above 39.5C): seek medical attention promptly. "
            "Emergency: fever above 40C, fever with stiff neck and rash (possible meningitis), "
            "fever with difficulty breathing, fever with confusion, fever in infant under 3 months. "
            "In India, fever with chills and rigors may indicate malaria — test required."
        )
    },
    # ── Headache ───────────────────────────────────────────────────────────────
    {
        "topic": "Headache",
        "content": (
            "Tension headache: most common, dull pressure around head, stress-related. "
            "Migraine: throbbing pain one side, nausea, light sensitivity, can last 4-72 hours. "
            "Cluster headache: severe pain around one eye, occurs in cycles. "
            "Home care: rest in dark quiet room, cold or warm compress, hydration, "
            "paracetamol or ibuprofen for tension headache. "
            "Red flags — see doctor immediately: sudden worst headache of life (thunderclap), "
            "headache with fever and stiff neck, headache after head injury, "
            "headache with vision changes or weakness, headache worse on lying down."
        )
    },
    # ── Chest pain ─────────────────────────────────────────────────────────────
    {
        "topic": "Chest Pain",
        "content": (
            "EMERGENCY: Chest pain can indicate heart attack. Call 108 immediately if: "
            "crushing or squeezing chest pain, pain radiating to left arm or jaw, "
            "chest pain with sweating and nausea, pain lasting more than 15 minutes, "
            "chest pain with shortness of breath. "
            "Other causes: acid reflux (burning after meals), costochondritis (sharp pain worsens on pressing), "
            "anxiety (tightness with rapid heartbeat), pleuritis (sharp pain worsens with breathing). "
            "Any new chest pain should be evaluated by a doctor. Do not self-treat chest pain."
        )
    },
    # ── Stomach and digestion ──────────────────────────────────────────────────
    {
        "topic": "Nausea and Vomiting",
        "content": (
            "Common causes: viral gastroenteritis, food poisoning, motion sickness, pregnancy. "
            "Home care: sip clear fluids slowly (ORS, coconut water, clear broth), "
            "BRAT diet (banana, rice, applesauce, toast) after vomiting settles, "
            "avoid solid food for 2-4 hours after vomiting, ginger tea helps nausea. "
            "See doctor if: vomiting blood or dark material, vomiting with severe headache, "
            "unable to keep any fluid down for 8 hours, signs of dehydration "
            "(no urination for 8+ hours, dry mouth, extreme weakness), "
            "high fever with vomiting, vomiting after head injury."
        )
    },
    {
        "topic": "Diarrhoea",
        "content": (
            "Acute diarrhoea most commonly caused by viral or bacterial infection or food poisoning. "
            "Key concern is dehydration — replace fluids and electrolytes urgently. "
            "ORS (oral rehydration solution) is essential — 1 litre water + 6 tsp sugar + 0.5 tsp salt. "
            "Coconut water is a good natural electrolyte. "
            "Continue eating soft foods: rice, curd, banana, boiled potato. "
            "Avoid: dairy (except curd), fried food, caffeine, raw vegetables. "
            "See doctor if: blood in stool, more than 6 loose motions per day, "
            "high fever above 39C, no improvement after 2 days, severe abdominal pain, "
            "signs of dehydration especially in children and elderly."
        )
    },
    # ── Respiratory ────────────────────────────────────────────────────────────
    {
        "topic": "Cough",
        "content": (
            "Acute cough under 3 weeks: usually viral infection. "
            "Subacute 3-8 weeks: post-infection, whooping cough. "
            "Chronic cough over 8 weeks: asthma, GERD, post-nasal drip, tuberculosis (TB) in India, lung issues. "
            "Home care: honey and ginger tea, steam inhalation, keep head elevated at night, "
            "humidifier if air is dry, avoid cold drinks and AC directly. "
            "Red flags: coughing blood, cough with high fever, cough with chest pain, "
            "chronic cough with weight loss and night sweats (TB symptoms), "
            "sudden severe cough with difficulty breathing. TB is prevalent in India — "
            "chronic cough over 2 weeks needs evaluation."
        )
    },
    {
        "topic": "Shortness of Breath",
        "content": (
            "EMERGENCY if: sudden onset, chest pain, bluish lips or fingers, "
            "cannot complete a sentence, breathing very fast. Call 108. "
            "Less urgent causes: asthma (wheezing, responds to inhaler), "
            "anaemia (gradual onset, fatigue, pallor), anxiety (with palpitations, tingling), "
            "COPD in smokers, severe obesity. "
            "Any new or worsening shortness of breath needs medical evaluation. "
            "Asthma patients: use rescue inhaler and seek care if no improvement."
        )
    },
    # ── Pain ───────────────────────────────────────────────────────────────────
    {
        "topic": "Back Pain",
        "content": (
            "Most back pain is mechanical — muscle strain, poor posture, lifting incorrectly. "
            "Home care for mechanical back pain: continue gentle activity (rest worsens it), "
            "hot or cold compress, paracetamol or ibuprofen, gentle stretching. "
            "Most improve within 4-6 weeks. "
            "See doctor if: pain radiates down leg below knee (sciatica), "
            "numbness or weakness in legs, bladder or bowel problems, "
            "pain after injury or fall, pain worse at night, "
            "back pain with fever (kidney infection), unexplained weight loss."
        )
    },
    {
        "topic": "Abdominal Pain",
        "content": (
            "Location guides diagnosis: "
            "Upper right — liver, gallbladder (gallstones cause sharp pain after fatty meals). "
            "Upper middle — stomach, acid reflux, ulcers, pancreatitis. "
            "Lower right — appendicitis (starts around navel, moves to lower right, worsens with movement). "
            "Lower left — constipation, diverticulitis. "
            "Generalised — gastroenteritis, IBS. "
            "EMERGENCY: severe sudden pain, pain with fever and vomiting, "
            "rigid board-like abdomen, pain radiating to back, suspected appendicitis. "
            "Women: lower abdominal pain may be gynaecological — ovarian cyst, ectopic pregnancy."
        )
    },
    # ── Skin ───────────────────────────────────────────────────────────────────
    {
        "topic": "Skin Rash",
        "content": (
            "Common causes in India: heat rash (prickly heat), allergic contact dermatitis, "
            "eczema, fungal infection (ringworm), chickenpox, scabies. "
            "Heat rash: small red bumps in sweaty areas, cool environment, loose clothing, calamine lotion. "
            "Allergic rash: identify and remove trigger, antihistamine for itching, calamine lotion. "
            "Fungal rash: antifungal cream (clotrimazole), keep area dry, loose cotton clothing. "
            "Red flags: rash with high fever and stiff neck (meningitis), "
            "rash after starting new medication, rash spreading rapidly, "
            "rash with difficulty breathing (severe allergy), widespread blistering rash."
        )
    },
    # ── Dehydration ────────────────────────────────────────────────────────────
    {
        "topic": "Dehydration",
        "content": (
            "Signs of dehydration: thirst, dark yellow urine, dry mouth, headache, fatigue, dizziness. "
            "Severe dehydration: no urination for 8+ hours, extreme fatigue, sunken eyes, "
            "confusion, rapid heartbeat — seek medical care immediately. "
            "Treatment: ORS is best — 1 litre water + 6 tsp sugar + 0.5 tsp salt. "
            "Coconut water, nimbu pani with salt and sugar also help. "
            "In India: dehydration is very common in summer, and during diarrhoea illness. "
            "Children and elderly dehydrate faster — act quickly."
        )
    },
    # ── Diabetes ───────────────────────────────────────────────────────────────
    {
        "topic": "Diabetes Symptoms",
        "content": (
            "Warning signs of undiagnosed diabetes: excessive thirst and urination, "
            "unexplained weight loss, fatigue, blurred vision, slow-healing wounds, "
            "frequent infections, tingling in hands and feet. "
            "India has one of the highest diabetes rates globally. "
            "Get fasting blood glucose test if any warning signs present. "
            "Low blood sugar (hypoglycaemia) in known diabetics: shakiness, sweating, confusion, "
            "rapid heartbeat — give 15g fast sugar immediately (glucose tablet, fruit juice, sugar). "
            "High blood sugar emergency: excessive urination, vomiting, confusion — seek medical care."
        )
    },
    # ── Mental health ──────────────────────────────────────────────────────────
    {
        "topic": "Anxiety and Stress",
        "content": (
            "Physical symptoms of anxiety: racing heart, chest tightness, shortness of breath, "
            "sweating, trembling, nausea, dizziness, headache. "
            "These symptoms can mimic physical illness — evaluation needed to rule out medical causes. "
            "Self-care: deep breathing (4-7-8 technique), regular exercise, adequate sleep, "
            "reduce caffeine and alcohol, mindfulness or meditation. "
            "When to seek help: anxiety interfering with daily life, panic attacks, "
            "anxiety with thoughts of self-harm. "
            "NIMHANS helpline India: 080-46110007. iCall: 9152987821."
        )
    },
    # ── First aid ──────────────────────────────────────────────────────────────
    {
        "topic": "Burns",
        "content": (
            "First degree burn (red, painful, no blisters): cool running water for 10-20 minutes, "
            "do not use ice, butter, or toothpaste. Aloe vera gel for comfort. "
            "Second degree burn (blisters form): cool water, cover loosely with clean cloth, "
            "do not burst blisters, see doctor. "
            "Third degree burn (white or charred skin, may not feel pain): emergency — call 108. "
            "Chemical burn: remove contaminated clothing, flush with large amounts of water 20 minutes. "
            "Seek medical attention for any burn larger than palm size, burns on face, hands, genitals, joints."
        )
    },
    {
        "topic": "Cuts and Wounds",
        "content": (
            "Minor cuts: apply firm pressure with clean cloth for 10-15 minutes to stop bleeding. "
            "Clean wound with clean running water, apply antiseptic (Betadine, Dettol diluted). "
            "Cover with sterile bandage. Change daily and watch for infection signs. "
            "See doctor if: bleeding does not stop after 15 minutes, wound is deep or gaping, "
            "wound from animal bite (rabies risk in India), wound is very dirty, "
            "no tetanus vaccination in 5 years, signs of infection (redness spreading, pus, fever). "
            "Animal bites: wash immediately with soap and water for 15 minutes, "
            "seek rabies post-exposure prophylaxis immediately."
        )
    },
    # ── Emergency recognition ──────────────────────────────────────────────────
    {
        "topic": "Heart Attack Signs",
        "content": (
            "Heart attack symptoms — call 108 immediately: "
            "Chest pain or pressure lasting more than a few minutes, "
            "pain spreading to left arm, shoulder, neck, jaw, or back, "
            "shortness of breath with or without chest pain, "
            "cold sweat, nausea, or lightheadedness, "
            "sudden feeling of doom or extreme anxiety. "
            "Women may have atypical symptoms: jaw pain, upper back pain, fatigue, nausea. "
            "Do NOT drive to hospital yourself. Chew one aspirin 325mg if not allergic while waiting. "
            "Time is critical — every minute matters."
        )
    },
    {
        "topic": "Stroke Recognition",
        "content": (
            "Remember FAST for stroke: "
            "F — Face drooping (one side droops or is numb, uneven smile), "
            "A — Arm weakness (one arm weak or numb, drifts down when raised), "
            "S — Speech difficulty (slurred, strange, unable to speak or understand), "
            "T — Time to call 108 immediately. "
            "Other signs: sudden severe headache, sudden vision loss, sudden confusion, "
            "sudden loss of balance or coordination. "
            "Stroke is a medical emergency. Treatment must begin within hours for best outcome. "
            "Do not give food or water — stroke can affect swallowing."
        )
    },
]


def get_all_knowledge_text() -> str:
    """Return all medical knowledge as one text for RAG indexing."""
    return "\n\n".join(
        f"TOPIC: {item['topic']}\n{item['content']}"
        for item in MEDICAL_KNOWLEDGE
    )


def search_knowledge(query: str, top_k: int = 3) -> list[dict]:
    """Simple keyword-based search over knowledge base."""
    query_lower = query.lower()
    scored      = []

    for item in MEDICAL_KNOWLEDGE:
        score = 0
        text  = (item["topic"] + " " + item["content"]).lower()

        for word in query_lower.split():
            if len(word) > 3 and word in text:
                score += text.count(word)

        if score > 0:
            scored.append({"topic": item["topic"], "content": item["content"], "score": score})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]