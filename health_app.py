# health_app.py
# streamlit run health_app.py

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from health_ai import (
    analyse_symptoms, get_first_aid,
    answer_health_question, get_medication_info,
    check_emergency
)

st.set_page_config(
    page_title="AI Health Assistant",
    page_icon="🏥",
    layout="wide"
)

# ── Emergency banner — always visible ─────────────────────────────────────────
st.error(
    "🚨 **Medical Emergency?** Call **108** (Ambulance) or **112** (Emergency) immediately. "
    "This tool is for general information only — NOT for emergencies."
)

# ── Session state ─────────────────────────────────────────────────────────────
if "chat_history" not in st.session_state: st.session_state.chat_history = []

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🏥 AI Health Assistant")
    st.caption("General health information · Not medical advice")

    st.divider()
    st.markdown("**Emergency numbers — India**")
    st.error("🚨 Ambulance: **108**")
    st.error("🚑 Emergency: **112**")
    st.warning("🏥 AIIMS: 011-26588500")
    st.warning("☎️ Health helpline: **104**")
    st.info("🧠 Mental health: **iCall 9152987821**")

    st.divider()
    st.markdown("**⚠️ Important disclaimer**")
    st.caption(
        "This tool provides general health information only. "
        "It does NOT diagnose conditions or prescribe treatments. "
        "Always consult a qualified doctor for medical advice. "
        "Information is for adults in India unless specified."
    )

# ── Main ──────────────────────────────────────────────────────────────────────
st.title("🏥 AI Health Assistant")
st.caption("Describe your symptoms for general health guidance · Always see a doctor for medical concerns")

tab1, tab2, tab3, tab4 = st.tabs([
    "🤒 Symptom Checker",
    "🩺 First Aid Guide",
    "💊 Medication Info",
    "💬 Health Q&A"
])

# ── Tab 1: Symptom checker ────────────────────────────────────────────────────
with tab1:
    st.subheader("Symptom Checker")
    st.caption("Describe your symptoms for general guidance — this does NOT replace a doctor")

    # Patient context
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.text_input("Age (optional):", placeholder="e.g. 35")
    with col2:
        gender = st.selectbox("Gender (optional):", ["Prefer not to say", "Male", "Female", "Other"])
        if gender == "Prefer not to say":
            gender = ""
    with col3:
        duration = st.selectbox(
            "Duration:",
            ["Just started", "Few hours", "1-2 days", "3-7 days", "More than a week", "Chronic/recurring"]
        )

    symptoms = st.text_area(
        "Describe your symptoms:",
        height      = 120,
        placeholder = (
            "e.g. I have a headache since yesterday, mild fever around 38C, "
            "runny nose and sore throat. No chest pain or difficulty breathing."
        )
    )

    context = st.text_input(
        "Any additional context (optional):",
        placeholder="e.g. I have diabetes, recently travelled, taking any medications"
    )

    # Quick symptom buttons
    st.markdown("**Common symptoms — quick select:**")
    quick_symptoms = [
        "Fever with headache and body aches",
        "Cough and sore throat",
        "Stomach pain and nausea",
        "Diarrhoea and vomiting",
        "Headache and dizziness",
        "Skin rash and itching",
    ]
    cols = st.columns(3)
    for i, sym in enumerate(quick_symptoms):
        if cols[i % 3].button(sym, key=f"sym_{i}", use_container_width=True):
            st.session_state["quick_symptom"] = sym

    if "quick_symptom" in st.session_state:
        symptoms = st.session_state.pop("quick_symptom")

    if st.button("Analyse symptoms", type="primary", disabled=not symptoms):

        # Emergency check first
        if check_emergency(symptoms):
            st.error(
                "🚨 **POSSIBLE EMERGENCY DETECTED**\n\n"
                "Your symptoms may indicate a serious medical emergency.\n\n"
                "**Call 108 immediately or go to the nearest emergency room.**\n\n"
                "Do not wait. Do not drive yourself."
            )
        else:
            with st.spinner("Analysing symptoms..."):
                result = analyse_symptoms(symptoms, age, gender, duration, context)

            # Severity banner
            severity = result.get("severity", "Soon")
            sev_label = result.get("severity_label", "")

            sev_colors = {
                "Emergency": st.error,
                "Urgent":    st.warning,
                "Soon":      st.warning,
                "Monitor":   st.info
            }
            sev_fn = sev_colors.get(severity, st.info)
            sev_fn(f"**{sev_label}** — {result.get('severity_explanation', '')}")

            st.divider()

            col1, col2 = st.columns(2)

            with col1:
                # Possible conditions
                st.subheader("Possible conditions")
                st.caption("These are possibilities — NOT a diagnosis")

                for condition in result.get("possible_conditions", []):
                    likelihood = condition.get("likelihood", "")
                    color      = {
                        "Common":      "🔴",
                        "Possible":    "🟡",
                        "Less likely": "🟢"
                    }.get(likelihood, "⚪")

                    with st.expander(
                        f"{color} {condition.get('condition', '')} — {likelihood}"
                    ):
                        st.markdown(condition.get("description", ""))

                # Red flags
                red_flags = result.get("red_flags", [])
                if red_flags:
                    st.divider()
                    st.subheader("⚠️ Red flags — see doctor immediately if:")
                    for flag in red_flags:
                        st.markdown(f"- {flag}")

            with col2:
                # Home care
                home_care = result.get("home_care", [])
                if home_care:
                    st.subheader("🏠 Home care guidance")
                    for i, step in enumerate(home_care, 1):
                        st.markdown(f"{i}. {step}")

                # When to see doctor
                st.divider()
                st.subheader("👨‍⚕️ When to see a doctor")
                st.markdown(result.get("when_to_see_doctor", "Consult a doctor."))

                # Questions for doctor
                questions = result.get("questions_to_ask", [])
                if questions:
                    st.divider()
                    st.subheader("❓ Questions to ask your doctor")
                    for q in questions:
                        st.markdown(f"- {q}")

            st.divider()
            st.warning(
                "⚠️ **This is general information only.** "
                "These are possible explanations, not a diagnosis. "
                "Please consult a qualified doctor for proper evaluation and treatment."
            )

# ── Tab 2: First aid ──────────────────────────────────────────────────────────
with tab2:
    st.subheader("First Aid Guide")
    st.caption("Step-by-step first aid for common emergencies")

    first_aid_topics = [
        "Minor cut or wound",
        "Burns — minor to moderate",
        "Choking in an adult",
        "Suspected broken bone or fracture",
        "Allergic reaction",
        "Fainting or loss of consciousness",
        "Nosebleed",
        "Eye injury or foreign object in eye",
        "Heat stroke or heat exhaustion",
        "Animal bite or dog bite",
        "Insect sting or bee sting",
        "Suspected food poisoning",
    ]

    col1, col2 = st.columns([2, 1])
    with col1:
        situation = st.text_input(
            "Describe the situation:",
            placeholder="e.g. Child swallowed something, minor burn on hand"
        )
    with col2:
        st.markdown("**Quick select:**")
        for i, topic in enumerate(first_aid_topics[:6]):
            if st.button(topic, key=f"fa_{i}", use_container_width=True):
                situation = topic

    if st.button("Get first aid steps", type="primary") and situation:
        with st.spinner("Getting first aid guidance..."):
            guide = get_first_aid(situation)
        st.markdown(guide)

# ── Tab 3: Medication info ────────────────────────────────────────────────────
with tab3:
    st.subheader("Medication Information")
    st.caption("General information about common medications — always follow doctor's prescription")

    common_meds = [
        "Paracetamol (Crocin, Dolo)",
        "Ibuprofen (Brufen)",
        "ORS (Oral Rehydration Salts)",
        "Cetirizine (antihistamine)",
        "Omeprazole (for acidity)",
        "Metformin (for diabetes)",
    ]

    medication = st.text_input(
        "Enter medication name:",
        placeholder="e.g. Paracetamol, Metformin, Cetirizine"
    )

    st.markdown("**Common medications:**")
    cols = st.columns(3)
    for i, med in enumerate(common_meds):
        if cols[i % 3].button(med, key=f"med_{i}", use_container_width=True):
            medication = med

    if st.button("Get medication info", type="primary") and medication:
        with st.spinner("Looking up medication information..."):
            info = get_medication_info(medication)
        st.markdown(info)
        st.error(
            "⚠️ Never change your medication dose without consulting your doctor. "
            "Information above is general — your doctor's prescription takes priority."
        )

# ── Tab 4: Health Q&A ─────────────────────────────────────────────────────────
with tab4:
    st.subheader("Health Q&A")
    st.caption("Ask any general health question")

    quick_questions = [
        "What are the signs of dehydration?",
        "How do I know if I have dengue or malaria?",
        "What is a normal blood pressure range?",
        "When should I go to emergency vs wait for appointment?",
        "What are signs of a blood sugar problem?",
        "How do I take ORS correctly?",
    ]

    cols = st.columns(2)
    for i, q in enumerate(quick_questions):
        if cols[i % 2].button(q, key=f"hq_{i}", use_container_width=True):
            st.session_state["health_q"] = q

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = (
        st.chat_input("Ask a health question...") or
        st.session_state.pop("health_q", None)
    )

    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Looking up health information..."):
                answer = answer_health_question(
                    question, st.session_state.chat_history[:-1]
                )
            st.markdown(answer)

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer}
        )