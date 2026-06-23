"""
Guidance Tools — Generate step-by-step application instructions for each scheme.
"""

from google.adk.tools import ToolContext
from ..config import KEY_USER_PROFILE, KEY_APP_PROGRESS
from ..data.schemes_db import get_scheme_by_id, get_all_schemes


# Detailed step-by-step guides per scheme (portal-specific)
SCHEME_STEPS: dict[str, list[dict]] = {
    "PM-KISAN": [
        {"step": 1, "title": "Visit Official Portal", "detail": "Go to https://pmkisan.gov.in on your phone or computer.", "icon": "🌐"},
        {"step": 2, "title": "Click 'Farmer Corner'", "detail": "On the homepage, click the 'Farmer Corner' button (top right).", "icon": "👨‍🌾"},
        {"step": 3, "title": "Select 'New Farmer Registration'", "detail": "Choose 'Rural Farmer Registration' or 'Urban Farmer Registration' based on your location.", "icon": "📝"},
        {"step": 4, "title": "Enter Aadhaar Number", "detail": "Enter your 12-digit Aadhaar number and verify with OTP sent to your registered mobile.", "icon": "🔢"},
        {"step": 5, "title": "Fill Personal Details", "detail": "Enter your name, category, bank account number, IFSC code, and land details.", "icon": "✍️"},
        {"step": 6, "title": "Enter Land Details", "detail": "Provide survey number, khasra number, and area of agricultural land.", "icon": "🌾"},
        {"step": 7, "title": "Upload Documents", "detail": "Upload scanned copies of Aadhaar, land records, and bank passbook.", "icon": "📤"},
        {"step": 8, "title": "Submit & Track", "detail": "Click Submit. Note your application number. Track status at pmkisan.gov.in > Beneficiary Status.", "icon": "✅"},
        {"step": 9, "title": "Bank Verification", "detail": "Your bank will verify account details within 7–15 days.", "icon": "🏦"},
        {"step": 10, "title": "Receive Installment", "detail": "First ₹2,000 credited directly to your bank account within 30 days of approval.", "icon": "💰"},
    ],
    "AB-PMJAY": [
        {"step": 1, "title": "Check Eligibility", "detail": "Visit https://mera.pmjay.gov.in or call 14555 to check if your family is on the beneficiary list.", "icon": "🔍"},
        {"step": 2, "title": "Locate Empanelled Hospital", "detail": "Use the hospital finder at pmjay.gov.in or call helpline to find nearest empanelled hospital.", "icon": "🏥"},
        {"step": 3, "title": "Visit Ayushman Mitra at Hospital", "detail": "Go to the Ayushman Bharat Mitra desk at the hospital with your Aadhaar card.", "icon": "🤝"},
        {"step": 4, "title": "Biometric Verification", "detail": "The Ayushman Mitra will verify your identity using biometric authentication.", "icon": "🔐"},
        {"step": 5, "title": "Get Golden Card / e-Card", "detail": "Receive your Ayushman Bharat Golden Card for cashless treatment.", "icon": "💳"},
        {"step": 6, "title": "Avail Cashless Treatment", "detail": "Present your card for any covered procedure. Hospital bills the government directly.", "icon": "🏨"},
    ],
    "PMKVY": [
        {"step": 1, "title": "Visit Official Website", "detail": "Go to https://www.pmkvyofficial.org or https://skillindiadigital.gov.in", "icon": "🌐"},
        {"step": 2, "title": "Register/Login", "detail": "Create an account with mobile number OTP verification.", "icon": "👤"},
        {"step": 3, "title": "Find Training Centre", "detail": "Enter your pin code to find nearest Training Centre (TC) affiliated with PMKVY.", "icon": "📍"},
        {"step": 4, "title": "Choose Job Role", "detail": "Browse 300+ job roles across sectors like IT, construction, retail, healthcare, beauty.", "icon": "💼"},
        {"step": 5, "title": "Enroll in Course", "detail": "Visit the Training Centre with Aadhaar card and enroll for your chosen course.", "icon": "📚"},
        {"step": 6, "title": "Complete Training", "detail": "Attend daily classes (typically 2–6 months). Biometric attendance is compulsory.", "icon": "🎓"},
        {"step": 7, "title": "Assessment", "detail": "Appear for assessment by Sector Skill Council (SSC) certified assessors.", "icon": "📋"},
        {"step": 8, "title": "Receive Certificate & Reward", "detail": "Get government-recognized certificate and monetary reward credited to bank account.", "icon": "🏆"},
    ],
    "MUDRA-LOAN": [
        {"step": 1, "title": "Identify Loan Category", "detail": "Decide: Shishu (up to ₹50K), Kishore (up to ₹5L), or Tarun (up to ₹10L) based on your need.", "icon": "💰"},
        {"step": 2, "title": "Prepare Business Plan", "detail": "Write a brief business plan: what business, how much investment, expected income, repayment plan.", "icon": "📄"},
        {"step": 3, "title": "Visit Nearest Bank/NBFC/MFI", "detail": "Go to any bank (SBI, PNB, HDFC, etc.), NBFC, or MFI. Ask for PM MUDRA Yojana loan.", "icon": "🏦"},
        {"step": 4, "title": "Fill Application Form", "detail": "Fill MUDRA loan application form (available at bank or at mudra.org.in).", "icon": "📝"},
        {"step": 5, "title": "Submit Documents", "detail": "Submit Aadhaar, PAN, business proof, last 6-month bank statement, passport photo.", "icon": "📤"},
        {"step": 6, "title": "Bank Verification", "detail": "Bank verifies documents and business plan (5–15 days).", "icon": "🔍"},
        {"step": 7, "title": "Loan Disbursement", "detail": "Approved amount credited to your account. Mudra Card (RuPay) issued for working capital.", "icon": "✅"},
    ],
    "NSP-POSTMATRIC": [
        {"step": 1, "title": "Register on NSP Portal", "detail": "Go to https://scholarships.gov.in and click 'New Registration'.", "icon": "🌐"},
        {"step": 2, "title": "Choose Scholarship Scheme", "detail": "Select your category (SC/ST/OBC) and scholarship scheme from the list.", "icon": "📋"},
        {"step": 3, "title": "Fill Application Form", "detail": "Enter personal details, institute details, bank account, and academic information.", "icon": "✍️"},
        {"step": 4, "title": "Upload Documents", "detail": "Upload Aadhaar, caste certificate, income certificate, mark sheets, admission letter.", "icon": "📤"},
        {"step": 5, "title": "Institute Verification", "detail": "Log in to NSP, submit to your institute. Institute will verify your enrollment.", "icon": "🏫"},
        {"step": 6, "title": "District Verification", "detail": "District scholarship committee verifies and approves (takes 2–4 weeks).", "icon": "✅"},
        {"step": 7, "title": "Scholarship Credited", "detail": "Amount credited to your Aadhaar-linked bank account via DBT.", "icon": "💰"},
    ],
}

# Generic steps for schemes without specific guides
GENERIC_STEPS = [
    {"step": 1, "title": "Visit Official Portal", "detail": "Go to the scheme's official website (provided below).", "icon": "🌐"},
    {"step": 2, "title": "Register / Login", "detail": "Create an account using your mobile number and Aadhaar OTP.", "icon": "👤"},
    {"step": 3, "title": "Find Application Form", "detail": "Look for 'Apply Now', 'New Registration', or 'Apply Online' button.", "icon": "📝"},
    {"step": 4, "title": "Fill Personal Details", "detail": "Enter your personal, financial, and address information accurately.", "icon": "✍️"},
    {"step": 5, "title": "Upload Documents", "detail": "Scan and upload required documents in PDF/JPG format (< 200KB each).", "icon": "📤"},
    {"step": 6, "title": "Submit Application", "detail": "Review all details, submit the form, and save your application reference number.", "icon": "✅"},
    {"step": 7, "title": "Track Application Status", "detail": "Use the reference number to track your application status on the portal.", "icon": "🔍"},
    {"step": 8, "title": "Offline Fallback", "detail": "If online is difficult, visit your nearest Common Service Centre (CSC / Jan Seva Kendra) for assisted application.", "icon": "🏪"},
]


def generate_application_steps(scheme_id: str, tool_context: ToolContext) -> dict:
    """
    Generate step-by-step application instructions for a specific government scheme.
    Includes portal links, tips, and Common Service Centre (CSC) fallback.

    Args:
        scheme_id: The scheme identifier (e.g. 'PM-KISAN', 'MUDRA-LOAN', 'PMKVY').

    Returns:
        dict with ordered application steps, portal URL, helpline, and tips.
    """
    scheme = get_scheme_by_id(scheme_id)
    if not scheme:
        all_schemes = get_all_schemes()
        matches = [s for s in all_schemes if scheme_id.lower() in s["name"].lower()]
        scheme = matches[0] if matches else None

    if not scheme:
        return {
            "status": "not_found",
            "message": f"Scheme '{scheme_id}' not found. Try searching by scheme name.",
        }

    # Get specific or generic steps
    steps = SCHEME_STEPS.get(scheme["id"], GENERIC_STEPS)

    # Format steps for display
    formatted_steps = []
    for s in steps:
        formatted_steps.append(
            f"Step {s['step']} {s['icon']} — **{s['title']}**\n   {s['detail']}"
        )

    # Track progress in session
    if KEY_APP_PROGRESS not in tool_context.state:
        tool_context.state[KEY_APP_PROGRESS] = {}
    tool_context.state[KEY_APP_PROGRESS][scheme["id"]] = {"status": "guidance_provided", "steps_total": len(steps)}

    profile = tool_context.state.get(KEY_USER_PROFILE, {})
    state = profile.get("state", "")

    return {
        "status": "success",
        "scheme_id": scheme["id"],
        "scheme_name": scheme["name"],
        "ministry": scheme["ministry"],
        "total_steps": len(steps),
        "steps": formatted_steps,
        "raw_steps": steps,
        "portal": scheme["portal"],
        "helpline": scheme.get("ministry_helpline", ""),
        "csc_finder": "https://locator.csccloud.in",
        "tips": [
            "⏰ Apply early in the financial year — scheme quotas fill up fast.",
            "📱 Use DigiLocker (digilocker.gov.in) to get digital copies of Aadhaar, mark sheets, etc.",
            "🏪 Your nearest Common Service Centre (CSC / Jan Seva Kendra) can help you apply if you face issues online.",
            f"📞 Call helpline {scheme.get('ministry_helpline', '1800-XXX-XXXX')} for any doubts.",
            "⚠️ Never pay any agent or middleman — all government scheme applications are FREE.",
        ],
        "state_specific_note": (
            f"If you are in {state}, check your state government portal for any additional state-level "
            f"top-up benefits under this scheme." if state else ""
        ),
    }
