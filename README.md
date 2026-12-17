# 🩺 MediGuide AI: Healthcare Guidance Assistant

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://medical-ai-assistant-2.streamlit.app/)
[![tests](https://github.com/Usman-Sultan7/medical_ai_assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/Usman-Sultan7/medical_ai_assistant/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-0F2742?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0F2742?style=flat-square&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-0F2742?style=flat-square&logo=openai&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-0F2742?style=flat-square&logo=streamlit&logoColor=white)

An **educational** AI assistant. You enter your symptoms in a short form, and it gives you plain-language guidance plus a structured summary to take to a doctor: urgency level, possible conditions to discuss, next steps, questions for your doctor and warning signs.

> ⚠️ **Medical disclaimer:** MediGuide AI is an educational prototype. It is **not** a doctor, a diagnosis, an emergency service or a medical treatment. Always consult a qualified healthcare professional, and seek emergency help in urgent situations. Please don't enter real personal health details into the public demo.

**Live demo:** https://medical-ai-assistant-2.streamlit.app/ (needs your own OpenAI API key; the free app may take ~30 seconds to wake up)
**Demo video and slides:** in [`docs/`](docs/)

---

## Features

- **Bring your own API key.** A start screen asks for an OpenAI key, does a basic format check (`sk-…`) and keeps the key only in the Streamlit session. It is never written to disk.
- **Symptom form.** Age, gender, symptoms (multi-select), duration, severity (1–10), existing conditions, current medications and notes.
- **Four output languages.** English, Urdu, Spanish or French.
- **Live streaming guidance.** A short, compassionate explanation streams onto the page as it is generated (`chain.stream()` + `st.write_stream`).
- **Structured assessment dashboard.** The model is asked for a fixed JSON schema, which the app shows as:
  - a colour-coded **urgency level**: LOW, MEDIUM, HIGH or **EMERGENCY** (with a "seek immediate help" alert)
  - tabs for *Possible conditions*, *Next steps* and *Questions for your doctor*
  - a highlighted **warning signs** box
- **Safety first:**
  - the system prompt forbids a confirmed diagnosis and always points to professional help
  - the disclaimer stays visible in the sidebar and on the main page
  - if the model returns invalid JSON, `safe_parse_json` shows a safe fallback ("Please consult a doctor") instead of crashing (covered by unit tests)
- **Response caching.** LangChain's `InMemoryCache` (default) or `SQLiteCache` for local use. An identical request reuses the cached structured assessment instead of calling the API again (the streamed narrative is always generated fresh).
- **Predictable output.** `gpt-4o-mini` runs at temperature 0.1.

## How it works

```mermaid
flowchart LR
    A[Symptom form] --> B[Prompt templates<br/>src/prompts.py]
    B --> C[ChatOpenAI gpt-4o-mini<br/>src/chains.py]
    C -->|stream| D[Live guidance narrative]
    C -->|JSON| E[safe_parse_json<br/>src/utils.py]
    E --> F[Urgency level, tabs<br/>and warning signs]
    G[(LLM cache<br/>memory or SQLite)] -.-> C
```

## Project structure

```text
medical_ai_assistant/
├── app.py                # Streamlit UI: API-key screen, symptom form, results dashboard
├── src/
│   ├── config.py         # form options and the medical disclaimer
│   ├── prompts.py        # system and human prompt templates (JSON schema)
│   ├── chains.py         # ChatOpenAI model, assessment chain and streaming chain
│   ├── cache_manager.py  # InMemoryCache / SQLiteCache setup
│   └── utils.py          # safe JSON parsing with a fallback
├── tests/                # pytest unit tests (run automatically by GitHub Actions)
├── docs/                 # presentation and demo video
└── requirements.txt
```

## Run it locally

You need Python 3.10+ and an OpenAI API key.

```bash
git clone https://github.com/Usman-Sultan7/medical_ai_assistant.git
cd medical_ai_assistant
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. Paste your OpenAI API key on the start screen; no `.env` file is needed.

Run the tests:

```bash
pip install pytest
pytest -q
```

> 💡 Each assessment makes **two** model calls: one for the streamed narrative and one for the JSON dashboard.

## Tech stack

| Layer | Tools |
|---|---|
| UI | Streamlit (forms, tabs, expanders, `st.write_stream`) |
| LLM orchestration | LangChain (`ChatPromptTemplate`, LCEL pipes, LLM cache) |
| Model | OpenAI `gpt-4o-mini` via `langchain-openai` |
| Testing | pytest, GitHub Actions |

## Limitations and next steps

- The symptom list is fixed at 8 common symptoms.
- An LLM can be wrong. The output is educational guidance, not medical advice.
- Planned next steps: validate the model's JSON with a Pydantic model, and add more symptoms.

## Author

**Usman Sultan**, Python & Generative AI Developer
[LinkedIn](https://www.linkedin.com/in/usman-sultan-b16a53356/) · [Portfolio](https://usman-sultan7.github.io/) · [GitHub](https://github.com/Usman-Sultan7)
