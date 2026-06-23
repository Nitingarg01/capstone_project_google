# 🇮🇳 JanSahayak AI — Government Scheme Eligibility Assistant

![JanSahayak AI Cover Banner](jansahayak_cover_banner.png)

> **AI-powered government welfare advisor** built with **Google ADK** and **Gemini 2.5 Flash**  
> Helps Indian citizens discover eligible government schemes, understand benefits, and apply successfully.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![Google ADK](https://img.shields.io/badge/Google%20ADK-1.0%2B-orange)](https://adk.dev)
[![Gemini 2.5 Flash](https://img.shields.io/badge/Gemini-2.5%20Flash-purple)](https://aistudio.google.com)
[![Free Tier](https://img.shields.io/badge/Google%20AI%20Studio-Free-green)](https://aistudio.google.com)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔍 **Direct Scheme Search** | Search schemes by topic — "schemes for farmers", "scholarship for girls", "housing subsidy" |
| 👤 **Personalized Discovery** | Collect profile → match 30+ schemes based on age, income, category, occupation |
| ✅ **Eligibility Check** | Detailed met/unmet criteria breakdown per scheme |
| 💡 **Benefits Explanation** | Plain language, real ₹ amounts, no jargon |
| 📋 **Document Checklist** | Personalized document list per scheme + category/occupation |
| 🚀 **Application Guidance** | Step-by-step portal instructions for major schemes |
| 🌐 **Live Government Data** | Supplements local DB with data.gov.in open API |
| 💾 **Session Memory** | Remembers profile — never asks the same question twice |

---

## 🏗️ Architecture

![JanSahayak AI System Architecture](jansahayak_architecture_diagram.png)

```
jansahayak/
├── agent.py                    ← Root orchestrator (ADK entry point)
├── config.py                   ← Model + session config
├── agents/
│   ├── profile_agent.py        ← Collects user demographics
│   ├── scheme_discovery_agent.py ← Finds schemes (profile + query modes)
│   ├── eligibility_agent.py    ← Checks eligibility with reasoning
│   ├── benefits_agent.py       ← Plain-language benefit explanation
│   ├── checklist_agent.py      ← Document checklist generator
│   └── guidance_agent.py       ← Step-by-step application guide
├── tools/
│   ├── profile_tools.py        ← Session state R/W for user profile
│   ├── scheme_tools.py         ← Local + live API scheme search
│   ├── eligibility_tools.py    ← Eligibility engine with criteria breakdown
│   ├── checklist_tools.py      ← Document list generator
│   └── guidance_tools.py       ← Application steps generator
└── data/
    └── schemes_db.py           ← 30+ schemes knowledge base with search
```

**Multi-agent flow:**
```
User Message
    ↓
root_agent (Gemini 2.5 Flash orchestrator)
    ├── AgentTool → profile_agent
    ├── AgentTool → scheme_discovery_agent  ← handles direct queries
    ├── AgentTool → eligibility_agent
    ├── AgentTool → benefits_agent
    ├── AgentTool → checklist_agent
    └── AgentTool → guidance_agent
```

---

## 🚀 Quick Start (Local — Free)

### Step 1: Prerequisites
```bash
# Requires Python 3.10+
python --version

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Get Free API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click **"Create API key"**
3. Copy your API key

### Step 3: Configure Environment
1. Copy the template:
   ```bash
   copy .env.example .env
   ```
2. Open `.env` and set your preferred provider:

#### Option A: Google AI Studio (Recommended Cloud)
*Get a free restricted key from [AI Studio](https://aistudio.google.com/app/apikey) (verify your phone number via SMS to enable full free quota).*
```env
GOOGLE_API_KEY=AQ.your_restricted_key_here
GEMINI_MODEL=gemini-2.0-flash
```

#### Option B: GitHub Models (Free & Fast Cloud)
*Get a free Personal Access Token from [GitHub Tokens Classic](https://github.com/settings/tokens).*
```env
GEMINI_MODEL=openai/gpt-4o-mini
OPENAI_API_BASE=https://models.inference.ai.azure.com
OPENAI_API_KEY=ghp_your_github_token_here
```

#### Option C: Local Offline Models (Ollama)
*Install [Ollama](https://ollama.com) and download Qwen 2.5: `ollama run qwen2.5:7b`.*
```env
GEMINI_MODEL=ollama/qwen2.5:7b
```

#### Option D: NVIDIA NIM (Cloud)
*Get free evaluation credits from [NVIDIA Build](https://build.nvidia.com).*
```env
GEMINI_MODEL=openai/meta/llama-3.1-8b-instruct
OPENAI_API_KEY=nvapi-your_key_here
OPENAI_API_BASE=https://integrate.api.nvidia.com/v1
```

### Step 4: Run the Agent
```bash
# Launch the ADK web interface
adk web jansahayak
```

Open your browser at **http://localhost:8000** 🎉

---

## 💬 Example Conversations

### Direct Scheme Query (No Profile Needed)
```
You: What schemes are available for farmers?
JanSahayak: 🌾 Here are top schemes for farmers:
  1. PM-KISAN — ₹6,000/year direct income support
  2. PMFBY — Crop insurance at 1.5% premium
  3. KCC — Credit up to ₹3 lakh at 7% interest
  4. PM KUSUM — 90% subsidy on solar pumps
  ...
```

### Personalized Eligibility Check
```
You: I am 45 years old SC farmer from Maharashtra with income 80,000/year
JanSahayak: I found 8 schemes you may be eligible for:
  ✅ PM-KISAN — You qualify! (farmer, 45 years, no income limit)
  ✅ PMFBY — You qualify! (active farmer)
  ✅ ADIP Scheme — Check disability status
  ...
```

### Document Checklist
```
You: What documents do I need for NSP Post-Matric Scholarship?
JanSahayak: 📋 Documents Required (SC Student):
  1. Aadhaar Card (original + photocopy)
  2. SC Certificate from Tehsildar
  3. Income Certificate (current year)
  4. Latest Mark Sheet
  5. Admission Letter
  ...
```

---

## 📊 Schemes Database

30+ schemes covering:

| Category | Schemes |
|----------|---------|
| 🌾 Agriculture | PM-KISAN, PMFBY, KCC, PMKSY, PM KUSUM |
| 🏠 Housing | PMAY-Gramin, PMAY-Urban |
| 🏥 Health | Ayushman Bharat PMJAY, PMSBY, PMJJBY, JSY |
| 📚 Education | NSP Post/Pre-Matric, PMSS, Vidya Lakshmi |
| 👩 Women | PM Ujjwala, BBBP, Mahila Shakti Kendra |
| 💼 Employment | PMKVY, PMEGP, MGNREGS |
| 🏦 Finance | PMJDY, MUDRA Loan, Atal Pension Yojana |
| 🚀 Startup | Stand-Up India, Startup India Initiative |
| ♿ Disability | ADIP Scheme, Accessible India Campaign |
| 👴 Senior Citizens | IGNOAPS, Varishtha Pension |
| ☀️ Solar | PM Surya Ghar, PM KUSUM |

---

## 🌐 Live Government API

JanSahayak supplements its local knowledge base with:
- **data.gov.in** open government data API (free, no auth for public datasets)
- **MyScheme portal** (best-effort scraping)

The agent gracefully falls back to the local database if live APIs are unavailable.

---

## ⚙️ Configuration

Edit `jansahayak/config.py` to customize:
```python
MODEL_NAME = "gemini-2.5-flash"   # Change model here
```

Or set in `.env`:
```env
GEMINI_MODEL=gemini-2.0-flash     # Override model
```

---

## 🧪 Testing

```bash
# Run the test suite
python test_agent.py

# Tests include:
# 1. Direct query mode (no profile)
# 2. Profile collection + scheme discovery
# 3. Farmer scenario (PM-KISAN)
# 4. Women schemes query
```

---

## ☁️ Optional: Production Deployment (Vertex AI Agent Engine)

> Requires Google Cloud Project with billing enabled.

```bash
# Install cloud dependencies
pip install google-cloud-aiplatform[adk]

# Authenticate
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID

# Set env vars
export GOOGLE_CLOUD_PROJECT=your-project-id
export GOOGLE_CLOUD_LOCATION=us-central1
export GCS_STAGING_BUCKET=gs://your-bucket

# Deploy
python deploy.py
```

---

## 🛡️ Safety & Disclaimers

- **Never guarantees approval** — always says final eligibility is government-determined
- **No personal data storage** — session state is in-memory only
- **No real Aadhaar/bank handling** — redirects to official portals
- **Anti-fraud warnings** — always reminds users applications are free

---

## 📞 Support

If the AI can't help, users are always directed to:
- 📞 Official scheme helplines (included per scheme)
- 🏪 Common Service Centres (CSC Locator: https://locator.csccloud.in)
- 🌐 MyScheme portal: https://myscheme.gov.in
- 📱 DigiLocker for documents: https://digilocker.gov.in

---

## 📄 License

Built for educational purposes as part of Google 5-Day AI Course Capstone Project.
Uses publicly available government scheme information.

---

*JanSahayak AI — Empowering every Indian citizen to access their rightful government benefits* 🇮🇳
