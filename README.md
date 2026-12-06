# AI Governance Toolkit

An independent open-source prototype for AI risk assessment and control evaluation.

## v0.1 capabilities

- Interactive local Streamlit dashboard
- AI system ownership and risk scenario capture
- Transparent inherent and estimated residual risk scoring
- Eight original starter control objectives grouped by the broad NIST AI RMF functions
- Evidence notes and JSON assessment export

No paid AI API or credentials required. Python 3.10+ recommended.

## Quick start

```sh
git clone https://github.com/divysrivastava-code/ai-governance-toolkit.git
cd ai-governance-toolkit
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the unit tests:

```sh
python -m unittest discover -s tests -v
```

## Methodology and limits

Read [the methodology](docs/methodology.md) and [synthetic example](examples/sample_assessment.json). Scores are illustrative prioritisation heuristics, not validated probabilities or compliance certifications. Control effectiveness is self-estimated, not inferred from checklist status. The toolkit is not affiliated with NIST or any employer.

## Roadmap

- Multiple risk records and system inventory
- Configurable scoring methodology and evidence review
- Report export and expanded controls
- Accessibility and usability feedback

Contributions and issue reports are welcome. Use only synthetic, public or authorised data. Never submit confidential employer or client information.

MIT license.
