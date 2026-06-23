"""
JanSahayak AI — Comprehensive Government Schemes Database
50+ Indian government schemes with structured eligibility criteria.

This serves as the primary knowledge base. The live API tool supplements
this with real-time data from data.gov.in and MyScheme portal.
"""

from typing import Any

# ─────────────────────────────────────────────────────────────────────────────
# Schema per scheme:
# {
#   "id": str,
#   "name": str,
#   "ministry": str,
#   "category": list[str],       # "agriculture", "education", "health", etc.
#   "description": str,
#   "benefits": list[str],
#   "eligibility": {
#       "min_age": int | None,
#       "max_age": int | None,
#       "gender": list[str] | None,   # ["Male"] | ["Female"] | None (any)
#       "max_income": int | None,     # annual income in ₹
#       "occupation": list[str] | None,
#       "category": list[str] | None, # ["SC","ST","OBC","General"] | None
#       "is_farmer": bool | None,
#       "is_student": bool | None,
#       "is_disabled": bool | None,
#       "is_bpl": bool | None,
#       "states": list[str] | None,   # None = all India
#   },
#   "documents": list[str],
#   "portal": str,
#   "ministry_helpline": str,
#   "tags": list[str],           # for free-text search
# }
# ─────────────────────────────────────────────────────────────────────────────

SCHEMES_DATABASE: list[dict[str, Any]] = [

    # ── AGRICULTURE ──────────────────────────────────────────────────────────

    {
        "id": "PM-KISAN",
        "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "ministry": "Ministry of Agriculture & Farmers' Welfare",
        "category": ["agriculture", "financial-support"],
        "description": "Direct income support of ₹6,000 per year to small and marginal farmer families.",
        "benefits": [
            "₹6,000 per year paid in 3 installments of ₹2,000 each",
            "Direct bank transfer every 4 months",
            "No application fee",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer"], "category": None,
            "is_farmer": True, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Land Records / Khasra-Khatauni", "Bank Passbook", "Mobile Number"],
        "portal": "https://pmkisan.gov.in",
        "ministry_helpline": "155261 / 1800-115-526",
        "tags": ["farmer", "income support", "direct benefit transfer", "kisan", "agriculture", "6000"],
    },

    {
        "id": "PMFBY",
        "name": "PMFBY (Pradhan Mantri Fasal Bima Yojana)",
        "ministry": "Ministry of Agriculture & Farmers' Welfare",
        "category": ["agriculture", "insurance"],
        "description": "Crop insurance scheme providing financial support to farmers suffering crop loss due to natural calamities.",
        "benefits": [
            "Insurance coverage for crop loss due to flood, drought, pest attack",
            "Premium as low as 1.5% for Rabi and 2% for Kharif crops",
            "Full sum insured amount paid on total crop loss",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer"], "category": None,
            "is_farmer": True, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Land Records", "Bank Passbook", "Sowing Certificate"],
        "portal": "https://pmfby.gov.in",
        "ministry_helpline": "1800-200-7710",
        "tags": ["crop insurance", "farmer", "flood", "drought", "fasal bima", "agriculture"],
    },

    {
        "id": "KCC",
        "name": "Kisan Credit Card (KCC)",
        "ministry": "Ministry of Agriculture & Farmers' Welfare",
        "category": ["agriculture", "credit"],
        "description": "Provides short-term credit for crop cultivation, post-harvest expenses, and allied activities.",
        "benefits": [
            "Credit up to ₹3 lakh at 7% interest (4% with prompt repayment)",
            "Flexible withdrawal as per crop cycle",
            "Accident insurance coverage of ₹50,000",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer"], "category": None,
            "is_farmer": True, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Land Records", "Passport Photo", "Bank Account Details"],
        "portal": "https://www.nabard.org/content1.aspx?id=572",
        "ministry_helpline": "1800-200-7710",
        "tags": ["credit", "loan", "kisan", "farmer", "KCC", "agriculture credit"],
    },

    {
        "id": "PMKSY",
        "name": "PM Krishi Sinchai Yojana (PMKSY)",
        "ministry": "Ministry of Jal Shakti",
        "category": ["agriculture", "irrigation"],
        "description": "Ensures access to water for all farms ('Har Khet Ko Pani') and improves water use efficiency.",
        "benefits": [
            "Subsidy of 55% for SC/ST farmers on drip/sprinkler irrigation",
            "Subsidy of 45% for other farmers",
            "Free bore well facility in water-scarce districts",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer"], "category": None,
            "is_farmer": True, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Land Records", "Bank Passbook", "Caste Certificate (if applicable)"],
        "portal": "https://pmksy.gov.in",
        "ministry_helpline": "1800-180-1551",
        "tags": ["irrigation", "water", "drip", "sprinkler", "har khet ko pani", "farming"],
    },

    # ── HOUSING ───────────────────────────────────────────────────────────────

    {
        "id": "PMAY-G",
        "name": "PMAY-Gramin (Pradhan Mantri Awas Yojana - Gramin)",
        "ministry": "Ministry of Rural Development",
        "category": ["housing", "rural"],
        "description": "Provides financial assistance for construction of pucca houses in rural areas.",
        "benefits": [
            "₹1.20 lakh per unit in plain areas",
            "₹1.30 lakh per unit in North-East / hilly areas",
            "Additional ₹12,000 under Swachh Bharat Mission for toilet",
            "90 days unskilled labour support under MGNREGS",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": 200000,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": True,
            "states": None,
        },
        "documents": ["Aadhaar Card", "BPL Card", "Bank Passbook", "Land Ownership Proof", "SECC Data Inclusion"],
        "portal": "https://pmayg.nic.in",
        "ministry_helpline": "1800-11-6446",
        "tags": ["housing", "rural", "home", "pucca house", "gramin", "BPL", "awas"],
    },

    {
        "id": "PMAY-U",
        "name": "PMAY-Urban (Pradhan Mantri Awas Yojana - Urban)",
        "ministry": "Ministry of Housing & Urban Affairs",
        "category": ["housing", "urban"],
        "description": "Housing for All initiative providing credit-linked subsidy and affordable housing in urban areas.",
        "benefits": [
            "Credit Linked Subsidy up to ₹2.67 lakh (EWS/LIG category)",
            "Subsidy on home loan interest: 6.5% for EWS, 4% for MIG-I, 3% for MIG-II",
            "Preference for women, disabled, minorities",
        ],
        "eligibility": {
            "min_age": 21, "max_age": None,
            "gender": None, "max_income": 1800000,  # ₹18 lakh for MIG-II
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Income Certificate", "Bank Passbook", "Property Documents", "Loan Sanction Letter"],
        "portal": "https://pmaymis.gov.in",
        "ministry_helpline": "1800-11-3377 / 1800-11-3388",
        "tags": ["housing", "urban", "home loan subsidy", "CLSS", "EWS", "LIG", "MIG", "awas"],
    },

    # ── HEALTH ────────────────────────────────────────────────────────────────

    {
        "id": "AB-PMJAY",
        "name": "Ayushman Bharat - PMJAY (PM Jan Arogya Yojana)",
        "ministry": "Ministry of Health & Family Welfare",
        "category": ["health", "insurance"],
        "description": "World's largest health insurance scheme — ₹5 lakh per family per year for secondary and tertiary care.",
        "benefits": [
            "Health cover of ₹5 lakh per family per year",
            "Coverage for 1,929 procedures across 27 specialties",
            "Cashless & paperless treatment at empanelled hospitals",
            "Pre and post-hospitalization expenses covered",
        ],
        "eligibility": {
            "min_age": None, "max_age": None,
            "gender": None, "max_income": 200000,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": True,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Ration Card", "SECC/BPL Certificate"],
        "portal": "https://pmjay.gov.in",
        "ministry_helpline": "14555 / 1800-111-565",
        "tags": ["health insurance", "medical", "hospital", "treatment", "ayushman", "5 lakh", "BPL", "PMJAY"],
    },

    {
        "id": "PM-SURAKSHA",
        "name": "PM Suraksha Bima Yojana (PMSBY)",
        "ministry": "Ministry of Finance",
        "category": ["insurance", "financial-support"],
        "description": "Accident insurance scheme offering ₹2 lakh coverage at just ₹20/year premium.",
        "benefits": [
            "₹2 lakh accidental death / total disability insurance",
            "₹1 lakh partial disability insurance",
            "Premium only ₹20 per year (auto-debited from bank)",
        ],
        "eligibility": {
            "min_age": 18, "max_age": 70,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Bank Account with Net Banking"],
        "portal": "https://www.jansuraksha.gov.in",
        "ministry_helpline": "1800-180-1111",
        "tags": ["accident insurance", "suraksha", "cheap insurance", "20 rupees", "disability"],
    },

    {
        "id": "PM-JJBY",
        "name": "PM Jeevan Jyoti Bima Yojana (PMJJBY)",
        "ministry": "Ministry of Finance",
        "category": ["insurance", "life-insurance"],
        "description": "Term life insurance offering ₹2 lakh coverage at ₹436/year.",
        "benefits": [
            "₹2 lakh life insurance for any cause of death",
            "Premium ₹436/year (auto-debited from bank account)",
            "Simple enrollment — no medical check-up required",
        ],
        "eligibility": {
            "min_age": 18, "max_age": 50,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Bank Account"],
        "portal": "https://www.jansuraksha.gov.in",
        "ministry_helpline": "1800-180-1111",
        "tags": ["life insurance", "jeevan jyoti", "death benefit", "term insurance", "jan suraksha"],
    },

    {
        "id": "JSSY",
        "name": "Janani Suraksha Yojana (JSY)",
        "ministry": "Ministry of Health & Family Welfare",
        "category": ["health", "women", "maternity"],
        "description": "Cash assistance to pregnant women for institutional delivery to reduce maternal and infant mortality.",
        "benefits": [
            "₹1,400 cash assistance in rural areas (Low Performing States)",
            "₹700 cash assistance in urban areas",
            "Free prenatal and postnatal care",
        ],
        "eligibility": {
            "min_age": None, "max_age": None,
            "gender": ["Female"], "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "ANC Card", "Bank Passbook"],
        "portal": "https://nhm.gov.in/index1.php?lang=1&level=3&sublinkid=841&lid=309",
        "ministry_helpline": "1800-180-1104",
        "tags": ["maternity", "pregnant", "delivery", "mother", "women", "janani suraksha", "childbirth"],
    },

    # ── EDUCATION ─────────────────────────────────────────────────────────────

    {
        "id": "NSP-POSTMATRIC",
        "name": "National Scholarship Portal - Post Matric Scholarship (SC/ST/OBC)",
        "ministry": "Ministry of Social Justice & Empowerment",
        "category": ["education", "scholarship"],
        "description": "Merit-cum-means scholarship for SC/ST/OBC students studying at post-matric level.",
        "benefits": [
            "Maintenance allowance: ₹380–₹1,200/month depending on course",
            "Course fee reimbursement up to ₹2,000/year",
            "Mandatory fee reimbursement for professional courses",
        ],
        "eligibility": {
            "min_age": None, "max_age": 35,
            "gender": None, "max_income": 250000,
            "occupation": ["Student"], "category": ["SC", "ST", "OBC"],
            "is_farmer": None, "is_student": True,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Caste Certificate", "Income Certificate", "Mark Sheets", "Admission Letter", "Bank Passbook"],
        "portal": "https://scholarships.gov.in",
        "ministry_helpline": "0120-6619540",
        "tags": ["scholarship", "SC", "ST", "OBC", "post matric", "student", "education", "NSP"],
    },

    {
        "id": "NSP-PREMATRIC",
        "name": "National Scholarship Portal - Pre Matric Scholarship (SC/ST/OBC)",
        "ministry": "Ministry of Social Justice & Empowerment",
        "category": ["education", "scholarship"],
        "description": "Scholarship for SC/ST/OBC students in classes 1-10 to prevent dropout.",
        "benefits": [
            "Day Scholar: ₹150–₹750/month",
            "Hostellers: ₹350–₹1,000/month",
            "Ad-hoc grant for books and stationery",
        ],
        "eligibility": {
            "min_age": 5, "max_age": 20,
            "gender": None, "max_income": 250000,
            "occupation": ["Student"], "category": ["SC", "ST", "OBC"],
            "is_farmer": None, "is_student": True,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Caste Certificate", "Income Certificate", "Mark Sheets", "Bank Passbook"],
        "portal": "https://scholarships.gov.in",
        "ministry_helpline": "0120-6619540",
        "tags": ["scholarship", "SC", "ST", "OBC", "pre matric", "school student", "NSP", "class 1 to 10"],
    },

    {
        "id": "PMSS",
        "name": "PM Scholarship Scheme (PMSS)",
        "ministry": "Ministry of Home Affairs / Defence",
        "category": ["education", "scholarship"],
        "description": "Scholarships for wards of ex-servicemen/police personnel for professional education.",
        "benefits": [
            "₹2,500/month for boys",
            "₹3,000/month for girls",
            "Duration: 1–5 years depending on course",
        ],
        "eligibility": {
            "min_age": 18, "max_age": 25,
            "gender": None, "max_income": None,
            "occupation": ["Student"], "category": None,
            "is_farmer": None, "is_student": True,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Ex-Serviceman Certificate", "PPO Number", "Mark Sheets", "Bank Passbook"],
        "portal": "https://ksb.gov.in",
        "ministry_helpline": "011-26173215",
        "tags": ["scholarship", "ex-serviceman", "defence", "police", "professional course", "PMSS"],
    },

    {
        "id": "VIDYALAKSHMI",
        "name": "Vidya Lakshmi Education Loan Portal",
        "ministry": "Ministry of Finance / Ministry of Education",
        "category": ["education", "loan"],
        "description": "Single-window platform for students to apply for education loans from multiple banks.",
        "benefits": [
            "Loans up to ₹6.5 lakh without collateral",
            "Loans above ₹6.5 lakh with collateral at subsidized rates",
            "Interest subsidy for economically weaker sections under CSIS",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Student"], "category": None,
            "is_farmer": None, "is_student": True,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Admission Letter", "Fee Structure", "Mark Sheets", "Bank Passbook", "Income Proof of Parents"],
        "portal": "https://www.vidyalakshmi.co.in",
        "ministry_helpline": "1800-267-7944",
        "tags": ["education loan", "student loan", "vidya lakshmi", "college", "bank loan"],
    },

    {
        "id": "BEGUM-HAZRAT-SCHOLARSHIP",
        "name": "Begum Hazrat Mahal National Scholarship (Minority Girls)",
        "ministry": "Ministry of Minority Affairs",
        "category": ["education", "scholarship", "women", "minority"],
        "description": "Scholarship for meritorious girls from minority communities studying in class 9–12.",
        "benefits": [
            "₹5,000 for class 9–10",
            "₹6,000 for class 11–12",
        ],
        "eligibility": {
            "min_age": 14, "max_age": 18,
            "gender": ["Female"], "max_income": 200000,
            "occupation": ["Student"], "category": None,
            "is_farmer": None, "is_student": True,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Minority Community Certificate", "Income Certificate", "Mark Sheets", "Bank Passbook"],
        "portal": "https://scholarships.gov.in",
        "ministry_helpline": "011-23388088",
        "tags": ["minority", "girl scholarship", "muslim", "christian", "sikh", "class 9 10 11 12", "girl education"],
    },

    # ── WOMEN ─────────────────────────────────────────────────────────────────

    {
        "id": "PM-UJJWALA",
        "name": "PM Ujjwala Yojana (PMUY)",
        "ministry": "Ministry of Petroleum & Natural Gas",
        "category": ["women", "energy", "financial-support"],
        "description": "Free LPG connection to BPL households to replace cooking with cleaner fuel.",
        "benefits": [
            "Free LPG connection (cylinder + stove + regulator)",
            "First refill free in many states",
            "EMI-based repayment of security deposit",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": ["Female"], "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": True,
            "states": None,
        },
        "documents": ["Aadhaar Card", "BPL Ration Card", "Bank Passbook", "Passport Photo"],
        "portal": "https://pmuy.gov.in",
        "ministry_helpline": "1906",
        "tags": ["LPG", "cooking gas", "women", "BPL", "ujjwala", "free connection", "cylinder"],
    },

    {
        "id": "BBBP",
        "name": "Beti Bachao Beti Padhao (BBBP)",
        "ministry": "Ministry of Women & Child Development",
        "category": ["women", "education"],
        "description": "Initiative to promote education and welfare of girl child, prevent sex-selective abortion.",
        "benefits": [
            "Sukanya Samriddhi Account with 8.2% interest",
            "Tax exemption under Section 80C",
            "Maturity amount on girl's 21st birthday",
        ],
        "eligibility": {
            "min_age": 0, "max_age": 10,
            "gender": ["Female"], "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Girl's Birth Certificate", "Aadhaar Card of Parent", "Bank Account"],
        "portal": "https://wcd.nic.in/bbbp-schemes",
        "ministry_helpline": "1800-180-1127",
        "tags": ["girl child", "beti bachao", "sukanya samriddhi", "girl education", "women empowerment"],
    },

    {
        "id": "MAHILA-SHAKTI-KENDRA",
        "name": "Mahila Shakti Kendra (MSK)",
        "ministry": "Ministry of Women & Child Development",
        "category": ["women", "empowerment"],
        "description": "Community-level programme to empower rural women with training, legal aid and digital literacy.",
        "benefits": [
            "Skill development and vocational training",
            "Legal awareness and rights education",
            "Digital literacy programmes",
            "Nutrition and health awareness",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": ["Female"], "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card"],
        "portal": "https://wcd.nic.in/schemes/mahila-shakti-kendra",
        "ministry_helpline": "011-23385468",
        "tags": ["women empowerment", "skill training", "rural women", "mahila", "legal aid"],
    },

    # ── EMPLOYMENT / YOUTH ────────────────────────────────────────────────────

    {
        "id": "PMKVY",
        "name": "PM Kaushal Vikas Yojana (PMKVY)",
        "ministry": "Ministry of Skill Development & Entrepreneurship",
        "category": ["employment", "skill-development"],
        "description": "Short-term skill training with certification and placement support for youth.",
        "benefits": [
            "Free skill training in 300+ job roles",
            "Government certification recognized by employers",
            "Monetary reward on certification (₹500–₹3,000 based on sector)",
            "Placement assistance",
        ],
        "eligibility": {
            "min_age": 15, "max_age": 45,
            "gender": None, "max_income": None,
            "occupation": ["Unemployed", "Student", "Self-Employed"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Educational Certificates", "Bank Passbook"],
        "portal": "https://www.pmkvyofficial.org",
        "ministry_helpline": "1800-123-9626",
        "tags": ["skill training", "youth", "job", "employment", "kaushal", "certificate", "free training"],
    },

    {
        "id": "PMEGP",
        "name": "PM Employment Generation Programme (PMEGP)",
        "ministry": "Ministry of MSME",
        "category": ["employment", "entrepreneurship"],
        "description": "Credit-linked subsidy for setting up micro-enterprises in non-farm sector.",
        "benefits": [
            "15–35% subsidy on project cost (higher for SC/ST/women/rural)",
            "Projects up to ₹50 lakh in manufacturing",
            "Projects up to ₹20 lakh in service sector",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Self-Employed", "Unemployed", "Business Owner"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Project Report", "Caste Certificate", "Educational Certificate", "Bank Account"],
        "portal": "https://www.kviconline.gov.in/pmegpeportal",
        "ministry_helpline": "1800-3000-0034",
        "tags": ["business loan", "subsidy", "startup", "MSME", "employment generation", "entrepreneur", "self employment"],
    },

    {
        "id": "STAND-UP-INDIA",
        "name": "Stand-Up India Scheme",
        "ministry": "Ministry of Finance",
        "category": ["entrepreneurship", "financial-support"],
        "description": "Bank loans for SC/ST and women entrepreneurs to set up greenfield enterprises.",
        "benefits": [
            "Loans from ₹10 lakh to ₹1 crore",
            "For manufacturing, services or trading sector",
            "Repayment tenure of 7 years",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Business Owner", "Self-Employed", "Unemployed"],
            "category": ["SC", "ST"],
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Caste/Category Certificate (SC/ST)", "Business Plan", "Bank Account"],
        "portal": "https://www.standupmitra.in",
        "ministry_helpline": "1800-180-1111",
        "tags": ["SC ST women entrepreneur", "loan", "business", "stand up india", "greenfield"],
    },

    {
        "id": "MUDRA-LOAN",
        "name": "PM MUDRA Yojana",
        "ministry": "Ministry of Finance",
        "category": ["entrepreneurship", "credit"],
        "description": "Collateral-free micro loans for small businesses under Shishu, Kishore, and Tarun categories.",
        "benefits": [
            "Shishu: up to ₹50,000",
            "Kishore: ₹50,001 – ₹5 lakh",
            "Tarun: ₹5 lakh – ₹10 lakh",
            "No collateral required",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Self-Employed", "Business Owner", "Farmer", "Unemployed"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Business Plan / Quotation", "Bank Passbook", "Passport Photo"],
        "portal": "https://www.mudra.org.in",
        "ministry_helpline": "1800-180-1111",
        "tags": ["mudra", "micro loan", "small business", "shishu", "kishore", "tarun", "entrepreneur", "no collateral"],
    },

    # ── FINANCIAL INCLUSION ───────────────────────────────────────────────────

    {
        "id": "PMJDY",
        "name": "PM Jan Dhan Yojana (PMJDY)",
        "ministry": "Ministry of Finance",
        "category": ["financial-inclusion", "banking"],
        "description": "Zero-balance bank account with overdraft facility and insurance coverage.",
        "benefits": [
            "Zero balance savings account",
            "RuPay debit card with ₹2 lakh accident cover",
            "Overdraft facility up to ₹10,000 after 6 months",
            "Life insurance cover of ₹30,000",
        ],
        "eligibility": {
            "min_age": 10, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card or any ID proof", "Passport Photo"],
        "portal": "https://pmjdy.gov.in",
        "ministry_helpline": "1800-11-0001",
        "tags": ["bank account", "zero balance", "jan dhan", "RuPay", "financial inclusion", "banking"],
    },

    {
        "id": "APY",
        "name": "Atal Pension Yojana (APY)",
        "ministry": "Ministry of Finance / PFRDA",
        "category": ["pension", "retirement"],
        "description": "Guaranteed pension scheme for unorganized sector workers after age 60.",
        "benefits": [
            "Guaranteed monthly pension of ₹1,000–₹5,000 after 60",
            "Government co-contribution of 50% up to ₹1,000/year (for new subscribers until 2015-16)",
            "Spouse eligible for same pension on death of subscriber",
        ],
        "eligibility": {
            "min_age": 18, "max_age": 40,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Bank Account", "Mobile Number"],
        "portal": "https://npscra.nsdl.co.in/scheme-details.php",
        "ministry_helpline": "1800-222-080",
        "tags": ["pension", "retirement", "atal pension", "APY", "unorganized sector", "old age"],
    },

    # ── DISABILITY ────────────────────────────────────────────────────────────

    {
        "id": "ADIP",
        "name": "ADIP Scheme (Assistance to Disabled Persons)",
        "ministry": "Ministry of Social Justice & Empowerment",
        "category": ["disability", "financial-support"],
        "description": "Free/subsidized assistive devices for persons with disabilities.",
        "benefits": [
            "Free aids and appliances for income ≤ ₹20,000/month",
            "50% subsidy for income ₹20,001–₹45,000/month",
            "Wheelchairs, hearing aids, crutches, artificial limbs, Braille kits",
        ],
        "eligibility": {
            "min_age": None, "max_age": None,
            "gender": None, "max_income": 540000,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": True, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Disability Certificate (40%+ disability)", "Income Certificate", "Passport Photo"],
        "portal": "https://alimco.in",
        "ministry_helpline": "1800-180-5129",
        "tags": ["disability", "disabled", "wheelchair", "hearing aid", "artificial limb", "assistive device", "divyang"],
    },

    {
        "id": "ACCESSIBLE-INDIA",
        "name": "Accessible India Campaign (Sugamya Bharat)",
        "ministry": "Ministry of Social Justice & Empowerment",
        "category": ["disability"],
        "description": "Universal accessibility for persons with disabilities in built environment, transport, and digital space.",
        "benefits": [
            "Accessible infrastructure in government buildings",
            "Accessible websites and ICT solutions",
            "Sign language interpreters in government offices",
        ],
        "eligibility": {
            "min_age": None, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": True, "is_bpl": None,
            "states": None,
        },
        "documents": ["Disability Certificate"],
        "portal": "https://accessibleindia.gov.in",
        "ministry_helpline": "1800-180-5129",
        "tags": ["disability", "accessibility", "divyang", "sugamya bharat", "infrastructure"],
    },

    # ── SENIOR CITIZENS ───────────────────────────────────────────────────────

    {
        "id": "IGNOAPS",
        "name": "Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
        "ministry": "Ministry of Rural Development",
        "category": ["pension", "senior-citizens"],
        "description": "Monthly pension for BPL senior citizens aged 60 and above.",
        "benefits": [
            "₹200/month for 60–79 years",
            "₹500/month for 80+ years",
            "State governments often add top-up",
        ],
        "eligibility": {
            "min_age": 60, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": True,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Age Proof", "BPL Certificate", "Bank Passbook"],
        "portal": "https://nsap.nic.in",
        "ministry_helpline": "1800-111-555",
        "tags": ["old age pension", "senior citizen", "BPL", "60 years", "IGNOAPS", "monthly pension"],
    },

    {
        "id": "VARISHTHA-PENSION",
        "name": "Varishtha Pension Bima Yojana (VPBY)",
        "ministry": "Ministry of Finance / LIC",
        "category": ["pension", "senior-citizens"],
        "description": "Guaranteed 9% return pension scheme for senior citizens aged 60+ via LIC.",
        "benefits": [
            "Guaranteed 9% per annum return",
            "Monthly/quarterly/half-yearly/annual pension options",
            "Purchase price returned to nominee on death",
        ],
        "eligibility": {
            "min_age": 60, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Age Proof", "Bank Account"],
        "portal": "https://licindia.in",
        "ministry_helpline": "1916",
        "tags": ["senior citizen", "pension", "LIC", "guaranteed return", "60 years", "retirement"],
    },

    # ── MGNREGA / RURAL ──────────────────────────────────────────────────────

    {
        "id": "MGNREGS",
        "name": "MGNREGS (Mahatma Gandhi National Rural Employment Guarantee Scheme)",
        "ministry": "Ministry of Rural Development",
        "category": ["employment", "rural"],
        "description": "Guarantees 100 days of unskilled wage employment per year for rural households.",
        "benefits": [
            "100 days of guaranteed employment per year",
            "Daily wage: state-specific (₹202–₹374/day)",
            "Work within 5 km of residence",
            "Compensation for unemployment",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer", "Unemployed", "Homemaker"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Job Card (issued by Gram Panchayat)", "Bank Passbook"],
        "portal": "https://nrega.nic.in",
        "ministry_helpline": "1800-111-555",
        "tags": ["100 days employment", "rural", "wage", "MGNREGA", "job card", "gram panchayat", "unskilled labor"],
    },

    # ── STARTUP / INNOVATION ──────────────────────────────────────────────────

    {
        "id": "STARTUP-INDIA",
        "name": "Startup India Initiative",
        "ministry": "Department for Promotion of Industry & Internal Trade (DPIIT)",
        "category": ["entrepreneurship", "startup"],
        "description": "Tax benefits, faster incorporation, funding access, and mentorship for recognized startups.",
        "benefits": [
            "3-year income tax holiday (any 3 out of first 10 years)",
            "Self-certification compliance under 9 labour & 3 environment laws",
            "Fast-track patent application at 80% reduced fee",
            "Access to ₹10,000 crore Fund of Funds",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Business Owner", "Self-Employed"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Company Registration Certificate", "PAN Card", "Aadhaar Card", "Business Plan"],
        "portal": "https://www.startupindia.gov.in",
        "ministry_helpline": "1800-115-565",
        "tags": ["startup", "innovation", "tax holiday", "entrepreneur", "DPIIT", "funding", "patent"],
    },

    # ── DIGITAL ───────────────────────────────────────────────────────────────

    {
        "id": "PM-WANI",
        "name": "PM Wi-Fi Access Network Interface (PM-WANI)",
        "ministry": "Department of Telecom",
        "category": ["digital", "connectivity"],
        "description": "Public Wi-Fi ecosystem to provide broadband connectivity through local outlets.",
        "benefits": [
            "Low-cost/free public Wi-Fi at local kirana/paan shops",
            "No license fee for Public Data Offices",
            "Revenue-sharing model for shop owners",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Self-Employed", "Business Owner"], "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "GST Registration (if any)", "Business Proof"],
        "portal": "https://dot.gov.in/pm-wani",
        "ministry_helpline": "1800-11-0303",
        "tags": ["wifi", "internet", "broadband", "digital", "kirana store", "connectivity", "PM WANI"],
    },

    # ── SOLAR / ENERGY ────────────────────────────────────────────────────────

    {
        "id": "PM-KUSUM",
        "name": "PM KUSUM Scheme (Solar Pumps for Farmers)",
        "ministry": "Ministry of New & Renewable Energy",
        "category": ["agriculture", "energy", "solar"],
        "description": "Solar pumps and power plants for farmers to reduce electricity cost and increase income.",
        "benefits": [
            "90% subsidy on solar pumps (60% central + 30% state in most states)",
            "Farmer pays only 10% of pump cost",
            "Extra power can be sold to DISCOM for income",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": ["Farmer"], "category": None,
            "is_farmer": True, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Land Records", "Bank Passbook", "No-objection Certificate (for grid connection)"],
        "portal": "https://mnre.gov.in/solar/schemes",
        "ministry_helpline": "1800-180-3333",
        "tags": ["solar", "solar pump", "farmer", "electricity", "kusum", "renewable energy", "subsidy"],
    },

    {
        "id": "PM-SURYA-GHAR",
        "name": "PM Surya Ghar Muft Bijli Yojana",
        "ministry": "Ministry of New & Renewable Energy",
        "category": ["energy", "solar", "housing"],
        "description": "Free rooftop solar installation providing up to 300 units of free electricity per month.",
        "benefits": [
            "Up to 300 units free electricity per month",
            "Central subsidy: ₹30,000 for 1kW, ₹60,000 for 2kW, ₹78,000 for 3kW+",
            "Excess power buyback by DISCOM",
        ],
        "eligibility": {
            "min_age": 18, "max_age": None,
            "gender": None, "max_income": None,
            "occupation": None, "category": None,
            "is_farmer": None, "is_student": None,
            "is_disabled": None, "is_bpl": None,
            "states": None,
        },
        "documents": ["Aadhaar Card", "Electricity Bill", "Bank Passbook", "Property Ownership Proof"],
        "portal": "https://pmsuryaghar.gov.in",
        "ministry_helpline": "1800-180-3333",
        "tags": ["solar", "rooftop solar", "free electricity", "surya ghar", "renewable", "300 units"],
    },
]


def get_all_schemes() -> list[dict]:
    """Return the complete schemes database."""
    return SCHEMES_DATABASE


def get_scheme_by_id(scheme_id: str) -> dict | None:
    """Return a single scheme by its ID."""
    for scheme in SCHEMES_DATABASE:
        if scheme["id"].upper() == scheme_id.upper():
            return scheme
    return None


def search_schemes_by_text(query: str) -> list[dict]:
    """
    Simple keyword-based search across scheme name, description, and tags.
    Returns schemes sorted by relevance score (number of matching keywords).
    """
    query_words = query.lower().split()
    results = []
    for scheme in SCHEMES_DATABASE:
        searchable = " ".join([
            scheme["name"].lower(),
            scheme["description"].lower(),
            " ".join(scheme["tags"]),
            " ".join(scheme["category"]),
            scheme["ministry"].lower(),
        ])
        score = sum(1 for word in query_words if word in searchable)
        if score > 0:
            results.append((score, scheme))
    results.sort(key=lambda x: x[0], reverse=True)
    return [s for _, s in results]


def filter_schemes_by_profile(profile: dict) -> list[tuple[int, dict]]:
    """
    Filter and rank schemes by user profile eligibility.
    Returns list of (relevance_score, scheme) sorted descending.
    """
    age            = profile.get("age")
    gender         = profile.get("gender")
    income         = profile.get("annual_income")
    occupation     = profile.get("occupation")
    category       = profile.get("category")
    is_farmer      = profile.get("is_farmer") or (occupation == "Farmer")
    is_student     = profile.get("is_student") or (occupation == "Student")
    is_disabled    = profile.get("is_disabled", False)
    is_bpl         = profile.get("is_bpl", False)
    has_business   = profile.get("has_business") or (occupation == "Business Owner")

    results = []
    for scheme in SCHEMES_DATABASE:
        e = scheme["eligibility"]
        score = 0
        disqualified = False

        # Hard disqualifiers
        if e["min_age"] is not None and age is not None and age < e["min_age"]:
            disqualified = True
        if e["max_age"] is not None and age is not None and age > e["max_age"]:
            disqualified = True
        if e["gender"] is not None and gender is not None and gender not in e["gender"]:
            disqualified = True
        if e["max_income"] is not None and income is not None and income > e["max_income"]:
            disqualified = True
        if e["category"] is not None and category is not None and category not in e["category"]:
            disqualified = True
        if e["is_farmer"] is True and not is_farmer:
            disqualified = True
        if e["is_student"] is True and not is_student:
            disqualified = True
        if e["is_disabled"] is True and not is_disabled:
            disqualified = True
        if e["is_bpl"] is True and not is_bpl:
            disqualified = True

        if disqualified:
            continue

        # Relevance scoring
        if occupation and e["occupation"] and occupation in e["occupation"]:
            score += 3
        if category and e["category"] and category in e["category"]:
            score += 2
        if gender and e["gender"] and gender in e["gender"]:
            score += 2
        if is_bpl and e["is_bpl"]:
            score += 2
        if is_farmer and e["is_farmer"]:
            score += 2
        if is_student and e["is_student"]:
            score += 2
        if is_disabled and e["is_disabled"]:
            score += 2
        score += 1  # base score for passing hard filters

        results.append((score, scheme))

    results.sort(key=lambda x: x[0], reverse=True)
    return results
