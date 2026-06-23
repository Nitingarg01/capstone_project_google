"""
Profile Tools — Read, write, and validate user profile in session state.
"""

from google.adk.tools import ToolContext
from ..config import KEY_USER_PROFILE, REQUIRED_FIELDS, PROFILE_FIELDS


def get_user_profile(tool_context: ToolContext) -> dict:
    """
    Retrieve the current user profile from session state.

    Returns:
        dict with user information collected so far.
        Empty dict if no profile has been collected yet.
    """
    profile = tool_context.state.get(KEY_USER_PROFILE, {})
    return {
        "profile": profile,
        "is_complete": _is_complete(profile),
        "missing_fields": _get_missing_fields(profile),
    }


def update_user_profile(field: str, value: str, tool_context: ToolContext) -> dict:
    """
    Update a single field in the user profile stored in session state.
    Call this immediately after the user answers a profile question.

    Args:
        field: The profile field name (e.g. 'age', 'state', 'occupation',
               'annual_income', 'gender', 'category', 'is_farmer',
               'is_student', 'is_disabled', 'is_bpl', 'has_business', 'name', 'district').
        value: The value provided by the user (always pass as string;
               type conversion is handled internally).

    Returns:
        dict with updated profile and list of remaining missing fields.
    """
    if KEY_USER_PROFILE not in tool_context.state:
        tool_context.state[KEY_USER_PROFILE] = {}

    profile = tool_context.state[KEY_USER_PROFILE]
    field_meta = PROFILE_FIELDS.get(field, {})
    field_type = field_meta.get("type", "str")

    # Type coercion
    try:
        if field_type == "int":
            # Handle formatted numbers like "1,50,000" or "1.5 lakh"
            clean = value.replace(",", "").replace(" ", "").lower()
            if "lakh" in clean:
                num = float(clean.replace("lakh", "")) * 100000
            elif "thousand" in clean or "k" in clean:
                num = float(clean.replace("thousand", "").replace("k", "")) * 1000
            else:
                num = float(clean)
            coerced = int(num)
        elif field_type == "bool":
            coerced = value.lower() in ("yes", "true", "1", "y", "haan", "ha")
        else:
            coerced = str(value).strip().title()
    except (ValueError, AttributeError):
        coerced = value

    profile[field] = coerced
    tool_context.state[KEY_USER_PROFILE] = profile

    missing = _get_missing_fields(profile)
    return {
        "status": "updated",
        "field": field,
        "value": coerced,
        "profile_complete": len(missing) == 0,
        "missing_fields": missing,
    }


def validate_profile_completeness(tool_context: ToolContext) -> dict:
    """
    Check which required profile fields are still missing.

    Returns:
        dict with 'is_complete' bool and 'missing_fields' list.
    """
    profile = tool_context.state.get(KEY_USER_PROFILE, {})
    missing = _get_missing_fields(profile)
    return {
        "is_complete": len(missing) == 0,
        "missing_fields": missing,
        "missing_labels": [PROFILE_FIELDS[f]["label"] for f in missing if f in PROFILE_FIELDS],
        "profile": profile,
    }


# ── Internal helpers ──────────────────────────────────────────────────────────

def _is_complete(profile: dict) -> bool:
    return all(profile.get(f) is not None for f in REQUIRED_FIELDS)


def _get_missing_fields(profile: dict) -> list[str]:
    return [f for f in REQUIRED_FIELDS if profile.get(f) is None]
