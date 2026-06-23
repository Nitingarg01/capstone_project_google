"""
JanSahayak AI — Configuration
Google AI Studio (free) deployment configuration.
Uses GOOGLE_API_KEY — no Vertex AI / GCP billing required.
"""

import os

# ── Model ──────────────────────────────────────────────────────────────────────
# gemini-2.0-flash: 15 RPM free tier  ← default (good for testing)
# gemini-2.5-flash:  5 RPM free tier  ← use if you need more powerful reasoning
# Switch via .env: GEMINI_MODEL=gemini-2.5-flash
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# ── Session State Keys ─────────────────────────────────────────────────────────
KEY_USER_PROFILE        = "user_profile"
KEY_SUGGESTED_SCHEMES   = "suggested_schemes"
KEY_ELIGIBILITY_RESULTS = "eligibility_results"
KEY_SELECTED_SCHEME     = "selected_scheme"
KEY_APP_PROGRESS        = "application_progress"
KEY_QUERY_HISTORY       = "query_history"

# ── Profile field definitions ──────────────────────────────────────────────────
PROFILE_FIELDS = {
    "name":           {"label": "Name",              "type": "str",  "required": False},
    "age":            {"label": "Age",               "type": "int",  "required": True},
    "gender":         {"label": "Gender",            "type": "str",  "required": True,
                       "options": ["Male", "Female", "Other"]},
    "state":          {"label": "State",             "type": "str",  "required": True},
    "district":       {"label": "District",          "type": "str",  "required": False},
    "occupation":     {"label": "Occupation",        "type": "str",  "required": True,
                       "options": ["Student", "Farmer", "Salaried", "Self-Employed",
                                   "Business Owner", "Unemployed", "Homemaker", "Other"]},
    "annual_income":  {"label": "Annual Income (₹)", "type": "int",  "required": True},
    "category":       {"label": "Category",          "type": "str",  "required": True,
                       "options": ["General", "OBC", "SC", "ST"]},
    "is_student":     {"label": "Student Status",    "type": "bool", "required": False},
    "is_farmer":      {"label": "Farmer Status",     "type": "bool", "required": False},
    "is_disabled":    {"label": "Disability Status", "type": "bool", "required": False},
    "is_bpl":         {"label": "BPL Card Holder",   "type": "bool", "required": False},
    "has_business":   {"label": "Business Owner",    "type": "bool", "required": False},
}

REQUIRED_FIELDS = [k for k, v in PROFILE_FIELDS.items() if v.get("required")]

# ── Indian States ──────────────────────────────────────────────────────────────
INDIAN_STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka",
    "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram",
    "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu",
    "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal",
    "Delhi", "Jammu & Kashmir", "Ladakh", "Puducherry", "Chandigarh",
]

# ── data.gov.in Open API ───────────────────────────────────────────────────────
# Free, no-auth-required open government data endpoints
DATAGOV_BASE_URL = "https://api.data.gov.in/resource"
DATAGOV_API_KEY  = "579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b"  # Public demo key

# ── MyScheme scrape fallback ───────────────────────────────────────────────────
MYSCHEME_BASE_URL = "https://www.myscheme.gov.in"
MYSCHEME_API_URL  = "https://www.myscheme.gov.in/api/v1/schemes"  # internal endpoint

# ── App metadata ──────────────────────────────────────────────────────────────
APP_NAME        = "JanSahayak AI"
APP_VERSION     = "1.0.0"
APP_DESCRIPTION = "AI-powered Government Scheme Eligibility Assistant for Indian Citizens"
