# 🇮🇳 JanSahayak AI (जन सहायक)
## Capstone Project Submission Report — Google 5-Day AI Course
**Project Name:** JanSahayak AI  
**Subtitle:** AI-Powered Government Scheme Eligibility & Application Assistant for Indian Citizens  

---

## 🧭 Project Gallery
Here are the official media assets generated for the project:

### Project Cover Banner
![JanSahayak AI Cover Banner](jansahayak_cover_banner.png)

### Multi-Agent System Architecture
![JanSahayak AI System Architecture](jansahayak_architecture_diagram.png)

---

# 🎯 Category 1: The Pitch (Problem, Solution, Value) — [30 Points]

## 1.1 The Problem: The Welfare Accessibility Gap in India
Every year, the Central and State governments of India allocate billions of rupees to social welfare schemes targeting farmers, students, low-income households, women, and marginalized communities. However, millions of eligible citizens fail to access these benefits due to three critical barriers:

1. **Information Asymmetry & Bureaucratic Jargon:** Scheme guidelines are written in complex, legalistic English or administrative Hindi. A typical citizen cannot easily decipher terms like "creamy layer OBC", "BPL categorization", or "collateral-free credit limits".
2. **The "Middleman" Exploitation:** Because the eligibility rules are confusing, rural citizens frequently rely on unauthorized agents or middlemen who charge high, illegal fees to process simple free government applications.
3. **Scattered Information:** Information is scattered across hundreds of different ministry portals (e.g., Agriculture, Finance, Minority Affairs), making it difficult to get a consolidated checklist of what a citizen is eligible for.

---

## 1.2 The Solution: JanSahayak AI (जन सहायक)
JanSahayak AI is an AI-powered conversational assistant that acts as a **virtual, friendly government welfare officer**. 

* **Conversational Profiling:** Instead of making users fill out long, intimidating forms, JanSahayak collects user demographics (age, state, income, category) through a friendly, natural chat conversation.
* **Direct Topic Search:** Users can bypass forms and ask questions directly: *"What schemes are available for SC category students in Punjab?"* or *"Show me solar pump subsidies."*
* **Detailed Reasoning:** For every matched scheme, the assistant explains **why** the user is eligible or **why** they are not, using clear bullet points.
* **Actionable Roadmaps:** It generates a personalized document checklist and step-by-step portal guidance so the citizen can apply themselves for free.

---

## 1.3 The Value Proposition
* **Democratization of Welfare:** Brings complex policy logic directly to the citizen's mobile screen in plain language.
* **Zero Middlemen Fees:** Empowers citizens with the exact checklists and links they need, saving them from paying bribes or processing fees to brokers.
* **Empowering Marginalized Groups:** Tailored search filters make it easy for rural farmers, low-income students, and women to discover specialized assistance programs.

---

# 🛠️ Category 2: The Implementation (Architecture, Code, AI) — [70 Points]

## 2.1 Technical Design & Architecture
JanSahayak AI is built as a **hierarchical multi-agent system** leveraging the **Google Agent Development Kit (ADK)**. 

### The Multi-Agent Design
The system splits the complex task of profile matching, database search, eligibility calculation, and application guidance into a supervisor (root) and **6 specialized sub-agents**:

```mermaid
graph TD
    User([User Chat Interface]) <--> Root[Root Agent: jansahayak_root]
    Root --> P[Profile Agent: profile_agent]
    Root --> S[Discovery Agent: scheme_discovery_agent]
    Root --> E[Eligibility Agent: eligibility_agent]
    Root --> B[Benefits Agent: benefits_agent]
    Root --> C[Checklist Agent: checklist_agent]
    Root --> G[Guidance Agent: guidance_agent]
    
    S --> LocalDB[(Local Schemes Database)]
    S --> LiveAPI[data.gov.in Live API]
```

### Role of Each Sub-Agent
| Agent Name | Technical Responsibility | Active Tool |
|------------|--------------------------|-------------|
| **jansahayak_root** | Supervisor. Routes user intent to the appropriate sub-agent and maintains memory. | `AgentTool` (all sub-agents) |
| **profile_agent** | Collects user demographics (age, state, income, category) and writes to session state. | `update_profile`, `get_profile` |
| **scheme_discovery_agent** | Searches local database and online APIs based on query or profile. | `search_schemes_by_profile`, `search_schemes_by_query` |
| **eligibility_agent** | Evaluates criteria limits (age caps, income caps) and computes met/unmet rules. | `calculate_eligibility` |
| **benefits_agent** | Formats and explains the financial benefits and assistance provided. | `explain_benefits` |
| **checklist_agent** | Builds standard and category-specific (e.g. SC certificate) document checklists. | `generate_document_checklist` |
| **guidance_agent** | Provides step-by-step application instructions and official links. | `get_application_guidance` |

---

## 2.2 Core Code Implementation

### 1. State Management (Memory)
Demographic data is stored in the ADK Session State so that the user never has to repeat themselves:
```python
# jansahayak/tools/profile_tools.py
from google.adk.tools import Tool
from jansahayak.config import KEY_USER_PROFILE

class UpdateProfileTool(Tool):
    def run(self, age: int, occupation: str, annual_income: int, state: str, category: str) -> dict:
        profile = {
            "age": age,
            "occupation": occupation,
            "annual_income": annual_income,
            "state": state,
            "category": category
        }
        self.session.state[KEY_USER_PROFILE] = profile
        return {"status": "success", "saved_profile": profile}
```

### 2. The Eligibility Engine
To ensure absolute reliability (preventing AI hallucination), eligibility rules are computed deterministically in a tool, and the AI agent explains the reasoning to the user:
```python
# jansahayak/tools/eligibility_tools.py
def calculate_eligibility(profile: dict, scheme: dict) -> dict:
    met = []
    unmet = []
    
    # 1. Income Check
    income_limit = scheme.get("income_limit")
    if income_limit and profile["annual_income"] > income_limit:
        unmet.append(f"Income ₹{profile['annual_income']} exceeds limit of ₹{income_limit}")
    else:
        met.append("Income criteria satisfied")
        
    # 2. Age Check
    max_age = scheme.get("max_age")
    if max_age and profile["age"] > max_age:
        unmet.append(f"Age {profile['age']} exceeds maximum age limit of {max_age}")
    else:
        met.append("Age criteria satisfied")
        
    eligible = len(unmet) == 0
    return {"eligible": eligible, "met": met, "unmet": unmet}
```

---

## 2.3 AI & Multi-Provider Integration (LiteLLM Wrapper)
While Google ADK natively communicates with Google Gemini, JanSahayak AI uses an **adaptable configuration layer** powered by **LiteLLM**. This enables the app to run on four different infrastructures without modifying the core agent code:

### 1. Google Gemini 2.0 Flash (Cloud Free Tier)
* **Configuration:** `GEMINI_MODEL=gemini-2.0-flash`
* **Strength:** High speed, native support, 15 Requests Per Minute (RPM) free-tier limit. (Requires SMS/Phone verification in Google AI Studio Classic Keys).

### 2. GitHub Models (Cloud Free Tier)
* **Configuration:** `GEMINI_MODEL=openai/gpt-4o-mini` with custom base URL.
* **Strength:** High-performance, zero-cost, and generous **150 requests per day** limit on fast Microsoft Azure servers.

### 3. Local Offline Mode (Edge Computing via Ollama)
* **Configuration:** `GEMINI_MODEL=ollama/qwen2.5:7b` (or `llama3.1`)
* **Strength:** 100% offline, private, runs locally utilizing the **13 TOPS NPU** of the Intel Core Ultra 5 processor. Perfect for remote areas with poor internet connection.

### 4. NVIDIA NIM (Cloud Evaluation)
* **Configuration:** `GEMINI_MODEL=openai/meta/llama-3.1-8b-instruct`
* **Strength:** Low latency (277ms response time) on NVIDIA's high-speed GPU clusters.

---

## 🛡️ Safety, Compliance & Trust
To function as a reliable government advisor, the agent adheres to strict safety boundaries:
1. **No Hallucinated Schemes:** It only matches schemes present in its verified local data files or retrieved from official government APIs (`data.gov.in`).
2. **Disclaimer Enforcement:** Every recommendation is followed by a disclaimer: *"Final eligibility is determined by the respective government authority. Applying for government schemes is 100% free; beware of brokers charging fees."*
3. **No PII Collection:** It explicitly refuses to collect or process sensitive identifiers like Aadhaar numbers, PAN cards, or bank passwords.

---

### 🏁 Summary of Verified Work
* **Core Agent Logic:** Completed and structured using ADK modular architectures.
* **Database Setup:** Populated with 30+ major Indian welfare schemes across 10 categories.
* **Test Suite:** Built and validated across Cloud (NVIDIA NIM/Gemini) and Local Offline (Ollama) providers.
* **Web UI:** Gradio-based interface running locally at `http://localhost:8000`.
