"""
Checklist Tools — Generate required document checklists for scheme applications.
"""

from google.adk.tools import ToolContext
from ..config import KEY_USER_PROFILE
from ..data.schemes_db import get_scheme_by_id, get_all_schemes


# Universal documents always needed
UNIVERSAL_DOCS = [
    "Aadhaar Card (original + photocopy)",
    "Passport-size photographs (4 copies)",
    "Active bank account passbook (first page with account details)",
]

# Category-specific additions
CATEGORY_DOCS = {
    "SC":  ["Scheduled Caste (SC) Certificate issued by Tehsildar/SDM"],
    "ST":  ["Scheduled Tribe (ST) Certificate issued by Tehsildar/SDM"],
    "OBC": ["Other Backward Class (OBC) Non-Creamy Layer Certificate"],
}

# Occupation-specific additions
OCCUPATION_DOCS = {
    "Farmer":       ["Land Records / Khasra-Khatauni / Patta", "Farmer ID / Kisan Card (if available)"],
    "Student":      ["Latest Mark Sheet / Bonafide Certificate", "Admission Letter from Institution"],
    "Salaried":     ["Salary Slip (last 3 months)", "Employer ID Card"],
    "Self-Employed":["Business Proof / Shop Registration Certificate", "ITR / GST Certificate"],
    "Business Owner": ["Business Registration Certificate", "GST Number", "ITR Last 2 Years"],
}


def generate_checklist(scheme_id: str, tool_context: ToolContext) -> dict:
    """
    Generate a complete document checklist for applying to a specific scheme.
    Personalizes the checklist based on the user's profile (category, occupation, etc.)

    Args:
        scheme_id: The scheme identifier (e.g. 'PM-KISAN', 'PMKVY', 'NSP-POSTMATRIC').

    Returns:
        dict with numbered checklist, download sources, and submission instructions.
    """
    profile = tool_context.state.get(KEY_USER_PROFILE, {})
    scheme  = get_scheme_by_id(scheme_id)

    if not scheme:
        all_schemes = get_all_schemes()
        matches = [s for s in all_schemes if scheme_id.lower() in s["name"].lower()]
        scheme = matches[0] if matches else None

    if not scheme:
        return {
            "status": "not_found",
            "message": f"Scheme '{scheme_id}' not found.",
        }

    # Build personalized checklist
    checklist = []
    seen = set()

    def add_doc(doc: str):
        if doc.lower() not in seen:
            seen.add(doc.lower())
            checklist.append(doc)

    # 1. Scheme-specific documents first
    for doc in scheme.get("documents", []):
        add_doc(doc)

    # 2. Universal documents
    for doc in UNIVERSAL_DOCS:
        add_doc(doc)

    # 3. Category-specific
    category = profile.get("category")
    if category and category in CATEGORY_DOCS:
        for doc in CATEGORY_DOCS[category]:
            add_doc(doc)

    # 4. Occupation-specific
    occupation = profile.get("occupation")
    if occupation and occupation in OCCUPATION_DOCS:
        for doc in OCCUPATION_DOCS[occupation]:
            add_doc(doc)

    # 5. Income certificate if scheme has income limit
    if scheme["eligibility"].get("max_income"):
        add_doc("Income Certificate issued by Tehsildar/Revenue Officer")

    # 6. Disability certificate if applicable
    if profile.get("is_disabled") and scheme["eligibility"].get("is_disabled"):
        add_doc("Disability Certificate showing 40%+ disability (issued by Civil Surgeon)")

    # Number the checklist
    numbered = [f"{i+1}. {doc}" for i, doc in enumerate(checklist)]

    # Tips per document type
    tips = [
        "💡 Keep both original and 2 photocopies of each document.",
        "💡 Aadhaar must be linked to your mobile number and bank account.",
        "💡 Income Certificate should be from the current financial year.",
        "💡 Bank account should be in YOUR name (joint accounts may be rejected).",
        "💡 Carry a pen-drive with scanned PDF copies for online portals.",
    ]

    return {
        "status": "success",
        "scheme_id": scheme["id"],
        "scheme_name": scheme["name"],
        "total_documents": len(checklist),
        "checklist": numbered,
        "raw_list": checklist,
        "tips": tips,
        "application_portal": scheme["portal"],
        "helpline": scheme.get("ministry_helpline", ""),
    }


def generate_checklist_for_all_eligible(tool_context: ToolContext) -> dict:
    """
    Generate document checklists for ALL schemes the user is eligible for.
    Identifies common documents needed across schemes to minimize paperwork.

    Returns:
        dict with per-scheme checklists and a master common-documents list.
    """
    eligibility_results = tool_context.state.get("eligibility_results", {})
    eligible_scheme_ids = [sid for sid, res in eligibility_results.items() if res.get("eligible")]

    if not eligible_scheme_ids:
        return {
            "status": "no_eligible_schemes",
            "message": "No eligible schemes found. Run evaluate_eligibility first.",
        }

    all_docs: list[list[str]] = []
    scheme_checklists = {}

    for sid in eligible_scheme_ids:
        result = generate_checklist(sid, tool_context)
        if result.get("status") == "success":
            scheme_checklists[sid] = {
                "scheme_name": result["scheme_name"],
                "checklist": result["checklist"],
            }
            all_docs.append(result.get("raw_list", []))

    # Find common documents
    if all_docs:
        from functools import reduce
        common = list(reduce(lambda a, b: set(a) & set(b), all_docs))
    else:
        common = []

    return {
        "status": "success",
        "eligible_schemes": len(eligible_scheme_ids),
        "scheme_checklists": scheme_checklists,
        "common_documents": common,
        "tip": f"Prepare {len(common)} common documents first, then add scheme-specific ones.",
    }
