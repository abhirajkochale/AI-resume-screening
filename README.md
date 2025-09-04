# 📄 AI-Powered Resume Screening Tool

A **Streamlit web app** that uses **AI embeddings** to rank resumes against a pasted job description.  
Built with [`sentence-transformers`](https://www.sbert.net/), it provides semantic matching (beyond keyword search) to help recruiters shortlist candidates faster.

---

## ✨ Features
- Upload **multiple PDF resumes** at once.
- Paste a **Job Description (JD)**.
- Ranks candidates by **semantic similarity** (not just keyword overlap).
- Shows results in an interactive **Streamlit table**.
- **Download results as CSV** for offline use.
- Caching for **faster re-runs**.

---

## 🚀 Quickstart

### 1. Clone the repo
```bash
git clone https://github.com/abhirajkochale/ai-resume-screening.git
cd ai-resume-screening
