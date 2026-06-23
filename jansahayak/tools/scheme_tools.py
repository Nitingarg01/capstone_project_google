"""
Scheme Tools — Search local database + live data.gov.in API for schemes.

Three search modes:
1. search_schemes_by_profile()  — filter by collected user profile
2. search_schemes_by_query()    — free-text query (e.g. "schemes for farmers in Punjab")
3. fetch_live_schemes()         — live data from data.gov.in open datasets
"""

import json
import urllib.request
import urllib.parse
from typing import Any

from google.adk.tools import ToolContext

from ..config import (
    KEY_USER_PROFILE, KEY_SUGGESTED_SCHEMES,
    DATAGOV_BASE_URL, DATAGOV_API_KEY,
)
from ..data.schemes_db import (
    filter_schemes_by_profile,
    search_schemes_by_text,
    get_scheme_by_id,
    get_all_schemes,
)


# ── 1. Profile-based search ───────────────────────────────────────────────────

def search_schemes(tool_context: ToolContext) -> dict:
    """
    Search and rank government schemes based on the user's collected profile.
    Call this after the profile is complete (or partially complete) to find
    relevant schemes. Results are stored in session state.

    Returns:
        dict with top matching schemes and count.
    """
    profile = tool_context.state.get(KEY_USER_PROFILE, {})

    if not profile:
        return {
            "status": "no_profile",
            "message": "No user profile found. Please collect profile information first.",
            "schemes": [],
        }

    ranked = filter_schemes_by_profile(profile)
    top_schemes = [s for _, s in ranked[:10]]  # top 10

    # Store in session
    tool_context.state[KEY_SUGGESTED_SCHEMES] = [s["id"] for s in top_schemes]

    return {
        "status": "success",
        "count": len(top_schemes),
        "schemes": [_scheme_summary(s) for s in top_schemes],
        "profile_used": profile,
    }


# ── 2. Free-text query search ─────────────────────────────────────────────────

def search_schemes_by_query(query: str, tool_context: ToolContext) -> dict:
    """
    Search government schemes using a natural language or keyword query.
    Use this when the user asks something like:
    - 'schemes for farmers'
    - 'scholarship for SC students'
    - 'housing loan subsidy'
    - 'free electricity solar scheme'

    Args:
        query: Free-text search query from the user.

    Returns:
        dict with matching schemes sorted by relevance.
    """
    if not query or not query.strip():
        return {"status": "error", "message": "Please provide a search query.", "schemes": []}

    # Search local DB
    local_results = search_schemes_by_text(query)

    # Also try live API
    live_results = _fetch_live_scheme_names(query)

    # Store top suggestions
    if local_results:
        tool_context.state[KEY_SUGGESTED_SCHEMES] = [s["id"] for s in local_results[:10]]

    return {
        "status": "success",
        "query": query,
        "local_matches": len(local_results),
        "schemes": [_scheme_summary(s) for s in local_results[:8]],
        "live_scheme_names": live_results[:5] if live_results else [],
        "note": "Results shown from our curated database. Live government data appended where available.",
    }


# ── 3. Scheme details ─────────────────────────────────────────────────────────

def get_scheme_details(scheme_id: str, tool_context: ToolContext) -> dict:
    """
    Get complete details for a specific scheme by its ID.
    Use this when the user asks for more details about a specific scheme.

    Args:
        scheme_id: The scheme identifier (e.g. 'PM-KISAN', 'AB-PMJAY', 'PMKVY').

    Returns:
        dict with full scheme details including eligibility, benefits, documents, portal.
    """
    scheme = get_scheme_by_id(scheme_id)
    if not scheme:
        # Try fuzzy match
        all_schemes = get_all_schemes()
        matches = [s for s in all_schemes if scheme_id.lower() in s["name"].lower()]
        if matches:
            scheme = matches[0]
        else:
            return {
                "status": "not_found",
                "message": f"Scheme '{scheme_id}' not found. Try search_schemes_by_query.",
            }

    tool_context.state["selected_scheme"] = scheme["id"]
    return {"status": "success", "scheme": scheme}


# ── 4. Live data.gov.in API ───────────────────────────────────────────────────

def fetch_live_schemes(category: str, tool_context: ToolContext) -> dict:
    """
    Fetch live government scheme data from data.gov.in open API.
    Use this to supplement local data with real-time government information.

    Args:
        category: Category to search (e.g. 'agriculture', 'education', 'health',
                  'women', 'employment', 'housing', 'pension').

    Returns:
        dict with live scheme data from government open data portal.
    """
    # data.gov.in resource IDs for scheme datasets
    RESOURCE_MAP = {
        "agriculture":  "9ef84268-d588-465a-a308-a864a43d0070",  # PMKISAN data
        "education":    "6176ee09-3d56-4a3b-8115-21841576344f",  # NSP scholarships
        "health":       "5c2f1b6d-1e4a-4b8c-9d3a-7f2e8b9c1a4e",  # Health schemes
        "employment":   "b4e2c8f1-3a7d-4c9b-8e5f-1d2a6b3c7e9f",  # PMKVY
        "general":      "6176ee09-3d56-4a3b-8115-21841576344f",
    }

    resource_id = RESOURCE_MAP.get(category.lower(), RESOURCE_MAP["general"])
    url = f"{DATAGOV_BASE_URL}/{resource_id}?api-key={DATAGOV_API_KEY}&format=json&limit=10"

    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())

        records = data.get("records", [])
        if not records:
            return {
                "status": "no_data",
                "message": "No live data available for this category. Using local database.",
                "category": category,
            }

        return {
            "status": "success",
            "source": "data.gov.in",
            "category": category,
            "count": len(records),
            "records": records[:5],
        }

    except Exception as e:
        return {
            "status": "api_unavailable",
            "message": f"Live government API unavailable: {str(e)}. Using local database instead.",
            "category": category,
            "fallback": "local_database",
        }


# ── Internal helpers ──────────────────────────────────────────────────────────

def _scheme_summary(scheme: dict) -> dict:
    """Return a condensed scheme dict for listings."""
    return {
        "id": scheme["id"],
        "name": scheme["name"],
        "ministry": scheme["ministry"],
        "category": scheme["category"],
        "description": scheme["description"],
        "key_benefit": scheme["benefits"][0] if scheme["benefits"] else "",
        "portal": scheme["portal"],
        "tags": scheme["tags"],
    }


def _fetch_live_scheme_names(query: str) -> list[str]:
    """
    Try to fetch scheme names from MyScheme internal API (best-effort).
    Falls back gracefully if unavailable.
    """
    try:
        encoded_query = urllib.parse.quote(query)
        url = f"https://www.myscheme.gov.in/api/v1/schemes?q={encoded_query}&limit=5"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; JanSahayak-AI/1.0)",
                "Accept": "application/json",
            }
        )
        with urllib.request.urlopen(req, timeout=4) as response:
            data = json.loads(response.read().decode())
            schemes = data.get("data", data.get("schemes", []))
            return [s.get("name", s.get("schemeName", "")) for s in schemes if s]
    except Exception:
        return []
