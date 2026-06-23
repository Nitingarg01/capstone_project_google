"""
Eligibility Tools — Evaluate user eligibility against specific scheme criteria.
"""

from google.adk.tools import ToolContext
from ..config import KEY_USER_PROFILE, KEY_ELIGIBILITY_RESULTS
from ..data.schemes_db import get_scheme_by_id, get_all_schemes


def evaluate_eligibility(scheme_id: str, tool_context: ToolContext) -> dict:
    """
    Evaluate whether the user is eligible for a specific government scheme.
    Compares user profile against scheme eligibility criteria and returns
    a detailed eligibility decision with reasons.

    Args:
        scheme_id: The scheme identifier (e.g. 'PM-KISAN', 'AB-PMJAY', 'NSP-POSTMATRIC').
                   Use 'ALL' to evaluate all suggested schemes at once.

    Returns:
        dict with eligible (bool), score, reason, met_criteria, unmet_criteria.
    """
    profile = tool_context.state.get(KEY_USER_PROFILE, {})
    if not profile:
        return {
            "status": "no_profile",
            "message": "Cannot evaluate eligibility without user profile. Please collect profile first.",
        }

    if scheme_id.upper() == "ALL":
        suggested = tool_context.state.get("suggested_schemes", [])
        if not suggested:
            return {
                "status": "no_schemes",
                "message": "No suggested schemes found. Run search_schemes first.",
            }
        results = {}
        for sid in suggested[:6]:  # limit to top 6
            scheme = get_scheme_by_id(sid)
            if scheme:
                results[sid] = _check_eligibility(profile, scheme)
        tool_context.state[KEY_ELIGIBILITY_RESULTS] = results
        return {
            "status": "success",
            "evaluations": results,
            "eligible_count": sum(1 for r in results.values() if r.get("eligible")),
        }

    # Single scheme evaluation
    scheme = get_scheme_by_id(scheme_id)
    if not scheme:
        # Try name search
        all_schemes = get_all_schemes()
        matches = [s for s in all_schemes if scheme_id.lower() in s["name"].lower()]
        if matches:
            scheme = matches[0]
        else:
            return {
                "status": "not_found",
                "message": f"Scheme '{scheme_id}' not found in database.",
            }

    result = _check_eligibility(profile, scheme)

    # Save to session
    if KEY_ELIGIBILITY_RESULTS not in tool_context.state:
        tool_context.state[KEY_ELIGIBILITY_RESULTS] = {}
    tool_context.state[KEY_ELIGIBILITY_RESULTS][scheme["id"]] = result

    return {
        "status": "success",
        "scheme_id": scheme["id"],
        "scheme_name": scheme["name"],
        **result,
    }


# ── Internal eligibility engine ────────────────────────────────────────────────

def _check_eligibility(profile: dict, scheme: dict) -> dict:
    """
    Core eligibility check — returns detailed breakdown.
    """
    e = scheme["eligibility"]
    met = []
    unmet = []
    warnings = []

    age           = profile.get("age")
    gender        = profile.get("gender")
    income        = profile.get("annual_income")
    occupation    = profile.get("occupation")
    category      = profile.get("category")
    is_farmer     = profile.get("is_farmer") or (occupation == "Farmer")
    is_student    = profile.get("is_student") or (occupation == "Student")
    is_disabled   = profile.get("is_disabled", False)
    is_bpl        = profile.get("is_bpl", False)

    eligible = True

    # ── Age checks ──
    if e["min_age"] is not None:
        if age is None:
            warnings.append(f"Age not provided — scheme requires minimum age {e['min_age']}")
        elif age >= e["min_age"]:
            met.append(f"Age {age} ≥ minimum required {e['min_age']}")
        else:
            unmet.append(f"Age {age} is below minimum required age of {e['min_age']}")
            eligible = False

    if e["max_age"] is not None:
        if age is None:
            warnings.append(f"Age not provided — scheme requires maximum age {e['max_age']}")
        elif age <= e["max_age"]:
            met.append(f"Age {age} ≤ maximum allowed {e['max_age']}")
        else:
            unmet.append(f"Age {age} exceeds maximum allowed age of {e['max_age']}")
            eligible = False

    # ── Gender check ──
    if e["gender"] is not None:
        if gender is None:
            warnings.append(f"Gender not provided — scheme is for {', '.join(e['gender'])}")
        elif gender in e["gender"]:
            met.append(f"Gender '{gender}' matches scheme requirement")
        else:
            unmet.append(f"Scheme is only for {', '.join(e['gender'])} — your gender: {gender}")
            eligible = False

    # ── Income check ──
    if e["max_income"] is not None:
        if income is None:
            warnings.append(f"Income not provided — scheme has income limit of ₹{e['max_income']:,}")
        elif income <= e["max_income"]:
            met.append(f"Annual income ₹{income:,} is within limit of ₹{e['max_income']:,}")
        else:
            unmet.append(f"Annual income ₹{income:,} exceeds scheme limit of ₹{e['max_income']:,}")
            eligible = False

    # ── Category check ──
    if e["category"] is not None:
        if category is None:
            warnings.append(f"Category not provided — scheme is for {', '.join(e['category'])}")
        elif category in e["category"]:
            met.append(f"Category '{category}' qualifies for this scheme")
        else:
            unmet.append(f"Scheme is only for {', '.join(e['category'])} — your category: {category}")
            eligible = False

    # ── Occupation / special status checks ──
    if e["occupation"] is not None:
        if occupation and occupation in e["occupation"]:
            met.append(f"Occupation '{occupation}' is eligible")
        elif occupation:
            unmet.append(f"Scheme is for {', '.join(e['occupation'])} — your occupation: {occupation}")
            eligible = False

    if e["is_farmer"] is True:
        if is_farmer:
            met.append("Farmer status confirmed")
        else:
            unmet.append("This scheme is exclusively for farmers")
            eligible = False

    if e["is_student"] is True:
        if is_student:
            met.append("Student status confirmed")
        else:
            unmet.append("This scheme is exclusively for students")
            eligible = False

    if e["is_disabled"] is True:
        if is_disabled:
            met.append("Disability status confirmed")
        else:
            unmet.append("This scheme requires a disability certificate (40%+ disability)")
            eligible = False

    if e["is_bpl"] is True:
        if is_bpl:
            met.append("BPL card holder status confirmed")
        else:
            unmet.append("This scheme requires a BPL (Below Poverty Line) card")
            eligible = False

    # ── State restriction ──
    if e["states"] is not None:
        state = profile.get("state")
        if state and state in e["states"]:
            met.append(f"State '{state}' is covered by this scheme")
        elif state:
            unmet.append(f"Scheme only available in: {', '.join(e['states'])}")
            eligible = False

    # ── Build reason string ──
    if eligible:
        reason = f"You meet all the eligibility criteria for {scheme['name']}."
        if warnings:
            reason += f" Note: {'; '.join(warnings)}"
    else:
        reason = f"You do not currently qualify. Reasons: {'; '.join(unmet)}."

    return {
        "eligible": eligible,
        "reason": reason,
        "met_criteria": met,
        "unmet_criteria": unmet,
        "warnings": warnings,
        "disclaimer": (
            "This is a preliminary check only. "
            "Final eligibility is determined by the respective government authority."
        ),
    }
