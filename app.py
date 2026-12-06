import json
import streamlit as st
from risk_engine import assess
from controls import CONTROLS

st.set_page_config(page_title="AI Governance Toolkit", layout="wide")
st.title("AI Governance & Assurance Toolkit")
st.caption("v0.1 prototype · local, rule-based assessment · no AI API required")
st.warning("Illustrative scoring only. Not certification or legal advice. Use synthetic or authorised data.")
name = st.text_input("AI system name", "Synthetic customer support assistant")
owner = st.text_input("Accountable owner", "Example owner")
risk = st.text_area("Risk scenario", "Incorrect responses could mislead users.")
likelihood = st.slider("Likelihood (1 rare – 5 almost certain)", 1, 5, 3)
impact = st.slider("Impact (1 minor – 5 severe)", 1, 5, 4)
effectiveness = st.slider("Estimated control effectiveness (%)", 0, 100, 0, 5)
evidence = st.text_area("Evidence and rationale for effectiveness estimate")
if effectiveness and not evidence.strip():
    st.warning("Document the basis for the effectiveness estimate before relying on residual risk.")
result = assess(likelihood, impact, effectiveness)
a, b = st.columns(2)
a.metric("Inherent risk / 25", result["inherent"], result["inherent_band"], delta_color="off")
b.metric("Estimated residual risk / 25", result["residual"], result["residual_band"], delta_color="off")
st.subheader("Starter control assessment")
rows = []
for code, function, objective, example in CONTROLS:
    with st.expander(f"{code} · {objective}"):
        st.caption(f"{function} | Example evidence: {example}")
        status = st.selectbox("Status", ["Not assessed", "Not implemented", "Partially implemented", "Implemented"], key=code)
        note = st.text_area("Evidence reference or finding", key=code+"_note")
        rows.append(dict(id=code, function=function, objective=objective, status=status, evidence=note))
st.subheader("Assessment overview")
st.dataframe(rows, use_container_width=True, hide_index=True)
report = dict(system=name, owner=owner, scenario=risk, likelihood=likelihood, impact=impact,
              estimated_effectiveness=effectiveness, rationale=evidence, scores=result,
              controls=rows, disclaimer="Illustrative self-assessment; not independently verified.")
st.download_button("Download assessment (JSON)", json.dumps(report, indent=2), "assessment.json", "application/json")
