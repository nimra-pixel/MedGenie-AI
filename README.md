# 🧬 MedGenie AI
### Context-Aware Medical Report & Explanation System

> AI-powered · Risk Analysis · Patient-Friendly Reports · Hackathon 2025

---

## 🧠 What It Does
MedGenie AI takes patient input and generates:
- 🔴 Risk Level (High / Medium / Low) — color coded
- 📋 Formal Doctor Report
- 💡 AI Reasoning (why that risk was assigned)
- 🙋 Patient-Friendly Explanation (simple language)

---

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| Streamlit | Frontend UI |
| Custom AI Layer | Simulated LLM report generation |
| Risk Engine | Keyword + severity scoring |

---

## ⚙️ How to Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/your-username/medgenie-ai.git
cd medgenie-ai
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
streamlit run app.py
```

**4. Open in browser**
https://medgenie-ai-t8hpbrt7pft5knxogdl3vw.streamlit.app/

---

## 🧪 Test Cases to Try

| Name | Age | Symptoms | Severity | Expected |
|------|-----|----------|----------|----------|
| Sara Ahmed | 45 | chest pain, difficulty breathing | 8 | 🔴 HIGH |
| Ali Hassan | 30 | fever, body ache | 5 | 🟠 MEDIUM |
| Zara Khan | 22 | mild headache | 2 | 🟢 LOW |

---

## 📂 Project Structure
<img width="1140" height="160" alt="image" src="https://github.com/user-attachments/assets/38651c27-9c5c-4c1b-832d-b10f471b6756" />

 
