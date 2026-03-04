import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# --- Page Configuration ---
st.set_page_config(page_title="Trust Ecology Toolkit", layout="wide")

# --- Title & Disclaimer ---
st.title("🛡️ Trust Ecology (Triad) Diagnostic Toolkit")
st.markdown("""
**Based on:** Hor (2026) *Trust Ecology: Calibrating Triadic, Processual Trust in Socio-Algorithmic Decision Systems*  
**Status:** ⚠️ Draft / Pre-Validation (Per Chapter 3). For research & diagnostic use only.
""")
st.warning("This tool is based on a dissertation proposal currently undergoing psychometric validation. Do not use for high-stakes regulatory compliance until final validation is complete.")

# --- Sidebar: Instructions ---
st.sidebar.header("Instructions")
st.sidebar.markdown("""
1. Reflect on a recent AI-assisted decision in your work.
2. Rate each statement (1 = Strongly Disagree, 7 = Strongly Agree).
3. Complete the Retrospective Critical Incident section if applicable.
4. Click **Calculate Diagnosis** at the bottom.
""")

# --- Survey Function ---
def survey_section(title, items, key_prefix, help_text=None):
    st.subheader(title)
    if help_text:
        st.markdown(f"*{help_text}*")
    scores = []
    for i, item in enumerate(items):
        score = st.slider(f"{i+1}. {item}", 1, 7, 4, key=f"{key_prefix}_{i}")
        scores.append(score)
    return np.mean(scores)

# --- Survey Items ---
st.header("Part 1: Assessment")

# Section 1: AI Explicability (Cognitive Trust)
explicability_items = [
    "The AI performs reliably and meets my expectations for accuracy in uncertain scenarios.",
    "The AI provides clear, understandable explanations for its recommendations.",
    "Explicable outputs from the AI reduce my doubts about its competence.",
    "I am confident in the AI's ability to support sound decisions in high-stakes contexts."
]
explicability_score = survey_section("Section 1: AI Explicability (Cognitive Trust)", explicability_items, "exp")

# Section 2: Human Stewardship (Relational Trust)
stewardship_items = [
    "The decision-maker demonstrates integrity when interpreting AI outputs.",
    "The leader prioritizes stakeholder well-being in AI integrations.",
    "The decision-maker communicates AI-related decisions with empathy, enhancing my confidence in the process.",
    "The decision-maker's expertise in AI contexts fosters my reliance on the process."
]
stewardship_score = survey_section("Section 2: Human Stewardship (Relational Trust)", stewardship_items, "stew")

# Section 3: Systemic Legitimacy (Outcome Fairness)
legitimacy_items = [
    "The outcome equitably distributes benefits and burdens among those affected.",
    "The decision process was transparent and procedurally fair.",
    "Affected parties were treated with respect throughout the decision process.",
    "I had a meaningful opportunity to raise concerns about the decision."
]
legitimacy_score = survey_section("Section 3: Systemic Legitimacy (Outcome Fairness)", legitimacy_items, "leg")

# Section 4: Interconnected Trust (Exploratory)
interconnect_items = [
    "When the AI makes an error, my trust in the human decision-maker also decreases.",
    "Fair outcomes make me more willing to rely on both the AI and the supervisor.",
    "The human steward's integrity compensates when AI explanations are unclear.",
    "Unfair outcomes make me question whether the AI was biased, even if technically accurate.",
    "I trust the AI more when I know there's human oversight to catch errors.",
    "When both the AI and human agree, but the outcome is unjust, I lose faith in the entire system.",
    "When I trust the human decision-maker, I am more willing to accept outcomes that initially seem unfair."
]
interconnect_score = survey_section("Section 4: Interconnected Trust (Exploratory)", interconnect_items, "int")

# Section 5: Retrospective Critical Incident Technique
st.header("Part 2: Retrospective Critical Incident Technique")
st.markdown("*Please answer these questions with reference to a specific trust-violating incident involving AI-assisted decision-making.*")

st.subheader("Temporal Recovery")
recovery_scale = ["Hours", "Days", "Weeks", "Months", "Never recovered"]
q1 = st.selectbox("1. How long did it take for your trust in the AI system to recover?", recovery_scale, key="rit_q1")
q2 = st.selectbox("2. How long did it take for your trust in the responsible decision-maker to recover?", recovery_scale, key="rit_q2")

st.subheader("Attributional Reappraisal")
q3 = st.slider("3. Did the unfair outcome make you doubt the AI's reliability, even though you had trusted it before?", 1, 7, 4, key="rit_q3")
q4 = st.slider("4. Did the unfair outcome make you doubt the decision-maker's integrity, even though you had trusted them before?", 1, 7, 4, key="rit_q4")

st.subheader("Behavioral Intention")
q5 = st.slider("5. After this incident, did you become more or less likely to accept AI recommendations in similar situations?", 1, 7, 4, key="rit_q5", help="1 = Much less likely, 7 = Much more likely")

st.subheader("Restoration Mechanisms")
q6_options = ["Explanation", "Apology", "Policy change", "Recourse option", "Leadership advocacy", "Correction of error", "Time", "Nothing helped", "Other"]
q6 = st.multiselect("6. What helped restore your trust? (Select all that apply)", q6_options, key="rit_q6")

st.subheader("Qualitative Context")
q7 = st.text_area("7. Briefly describe any other details about how trust was affected or repaired.", key="rit_q7")

q8 = st.radio("8. Did the fairness of later outcomes help restore your confidence in the overall decision-making system?", 
              ["Yes", "No", "Unsure"], key="rit_q8")

# --- Calculation & Diagnosis ---
st.header("Part 3: Diagnosis")

if st.button("Calculate Diagnosis"):
    scores = {
        "AI Explicability": explicability_score,
        "Human Stewardship": stewardship_score,
        "Systemic Legitimacy": legitimacy_score,
        "Interconnected Trust": interconnect_score
    }

    # Display Scores Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Explicability", f"{explicability_score:.2f}")
    with col2:
        st.metric("Stewardship", f"{stewardship_score:.2f}")
    with col3:
        st.metric("Legitimacy", f"{legitimacy_score:.2f}")
    with col4:
        st.metric("Interconnection", f"{interconnect_score:.2f}")

    # Diagnostic Matrix
    st.subheader("🔍 Trust Fracture Profile")

    def get_status(score):
        if score <= 3.0:
            return "🔴 Critical Fracture"
        elif score <= 5.0:
            return "🟡 Moderate / Caution"
        else:
            return "🟢 High / Resilient"

    status_exp = get_status(explicability_score)
    status_stew = get_status(stewardship_score)
    status_leg = get_status(legitimacy_score)

    st.write(f"**AI Explicability:** {status_exp}")
    st.write(f"**Human Stewardship:** {status_stew}")
    st.write(f"**Systemic Legitimacy:** {status_leg}")

    # --- Intervention Logic (FIXED) ---
    st.subheader("💡 Recommended Intervention")
    
    if explicability_score <= 3.0 and stewardship_score <= 3.0 and legitimacy_score <= 3.0:
        st.error("**⛔ Systemic Collapse:** All dimensions fractured. **Action:** Pause & Reset. Halt AI deployment. Conduct full audit. Rebuild governance.")
    elif legitimacy_score <= 3.0:
        st.error("**⚖️ The Justice Deficit:** Outcomes are perceived as unfair. **Action:** Review appeal mechanisms, audit outcome equity, establish recourse options.")
    elif explicability_score <= 3.0:
        st.warning("**📦 The Black Box:** Tech is not understood. **Action:** Enhance transparency, improve visualizations, provide 'why' behind recommendations.")
    elif stewardship_score <= 3.0:
        st.warning("**👤 The Oversight Gap:** Leadership trust is low. **Action:** Leadership training on stewardship integrity, communication empathy, visible oversight.")
    elif explicability_score > 5.0 and stewardship_score > 5.0 and legitimacy_score > 5.0:
        st.success("**🛡️ Resilient Triad:** Trust is stable. **Action:** Maintain & Monitor. Use tool periodically to detect early erosion.")
    else:
        st.info("**⚠️ Mixed / Moderate State:** Trust is neither critical nor fully resilient. **Action:** Focus on the lowest scoring dimension above. Monitor for erosion.")

    # --- Radar Chart for Core Triad ---
    st.subheader("📊 Trust Ecology Radar (Core Triad)")
    st.markdown("*Visualizing the structural balance of the three core dimensions.*")

    categories = ['AI Explicability', 'Human Stewardship', 'Systemic Legitimacy']
    values = [explicability_score, stewardship_score, legitimacy_score]
    values_closed = values + [values[0]]
    categories_closed = categories + [categories[0]]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values_closed,
        theta=categories_closed,
        fill='toself',
        name='Trust Score',
        line_color='#1f77b4',
        fillcolor='rgba(31, 119, 180, 0.4)'
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 7], tickvals=list(range(8))),
            angularaxis=dict(direction="clockwise", period=3)
        ),
        showlegend=False,
        height=500,
        margin=dict(t=30, b=30, l=30, r=30)
    )
    st.plotly_chart(fig, use_container_width=True)

    # --- Processual Variable Display ---
    st.subheader("🔄 Processual Variable: Interconnected Trust")
    st.markdown(f"""
    **Score:** {interconnect_score:.2f} | **Status:** {get_status(interconnect_score)}
    
    *Note: Unlike the structural triad above, this variable represents the dynamic flow and dependency between the elements.*
    """)
    st.progress(interconnect_score / 7.0)

    # --- Structured Coverage Table ---
    st.subheader("📋 Structured Coverage & Item Mapping")
    st.markdown("*This table explains the purpose of each section and how items map to theoretical facets.*")
    
    coverage_data = {
        "Section": [
            "AI Explicability",
            "Human Stewardship", 
            "Systemic Legitimacy",
            "Interconnected Trust",
            "Retrospective Critical Incident Technique"
        ],
        "Facets Covered": [
            "Reliability, transparency, competence, confidence",
            "Integrity, benevolence, empathy, expertise",
            "Distributive, procedural, interactional justice, voice",
            "Fracture spread, reinforcement, compensation, repair, cascade",
            "Temporal recovery, attributional reappraisal, behavioral intention, intervention taxonomy, systemic recovery"
        ],
        "Items": ["1–4", "5–8", "9–12", "13–19", "20–27"],
        "Purpose": [
            "Measure cognitive trust in AI system performance",
            "Measure relational trust in human oversight",
            "Measure perceived fairness of outcomes and process",
            "Capture dynamic interdependencies between trust targets",
            "Operationalize triadic logic in repair contexts; capture fracture spreading and restoration mechanisms"
        ]
    }
    
    coverage_df = pd.DataFrame(coverage_data)
    st.dataframe(coverage_df, use_container_width=True, hide_index=True)
    
    # Critical Incident Summary
    st.markdown("#### 🔍 Critical Incident Insights")
    st.markdown(f"""
    - **AI Trust Recovery:** {q1} | **Human Trust Recovery:** {q2}
    - **Retroactive Doubt (AI):** {q3}/7 | **Retroactive Doubt (Human):** {q4}/7
    - **Future Acceptance Intention:** {q5}/7
    - **Restoration Mechanisms Selected:** {', '.join(q6) if q6 else 'None'}
    - **Systemic Legitimacy Recovery:** {q8}
    """)
    if q7:
        st.markdown(f"**Qualitative Note:** *{q7}*")

# --- Footer ---
st.markdown("---")
st.caption("Generated based on Trust Ecology Dissertation Proposal (Hor, 2026). Appendix A & Chapter 4.")