"""
JanSahayak AI — Local Test Runner (Rate-Limit Safe)
=====================================================
Test your agent locally without the ADK web UI.
Run with: python test_agent.py

Free tier limits:
  gemini-2.0-flash: 15 RPM  <- default (set in config.py)
  gemini-2.5-flash:  5 RPM

Each test sends 1 message to avoid hitting limits.
For multi-turn conversations use: adk web jansahayak
"""

import sys
import asyncio
import os
import re
from dotenv import load_dotenv

# Force UTF-8 encoding for Windows terminals to prevent Rupee symbol (₹) crashes
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

load_dotenv()

# -- API Key Validation --------------------------------------------------------
def validate_api_key():
    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    if model.startswith("groq/"):
        key = os.getenv("GROQ_API_KEY", "")
        if not key or key in ("your_groq_api_key_here", "gsk_..."):
            print("ERROR: GROQ_API_KEY is not set in your .env file")
            print()
            print("  Open: .env")
            print("  Set:  GROQ_API_KEY=your_actual_groq_key_here")
            print()
            print("  Get a FREE key at: https://console.groq.com")
            return False
        if not key.startswith("gsk_"):
            print("ERROR: Your Groq API key format is WRONG.")
            print(f"  Your key starts with: '{key[:4]}...'")
            print("  Expected format:      'gsk_...' (starts with gsk_)")
            return False
        print(f"OK: Groq API key format correct (starts with '{key[:6]}...')")
        return True
    elif model.startswith("openai/"):
        key = os.getenv("OPENAI_API_KEY", "")
        base_url = os.getenv("OPENAI_API_BASE", "")
        if not key or "your_" in key or "nvapi-" not in key:
            print("ERROR: OPENAI_API_KEY (NVIDIA NIM Key) is not set in your .env file")
            print()
            print("  Open: .env")
            print("  Set:  OPENAI_API_KEY=nvapi-your_actual_nvidia_key_here")
            print()
            print("  Get a FREE key at: https://build.nvidia.com")
            return False
        if not key.startswith("nvapi-"):
            print("ERROR: Your NVIDIA API key format is WRONG.")
            print(f"  Your key starts with: '{key[:6]}...'")
            print("  Expected format:      'nvapi-...' (starts with nvapi-)")
            return False
        if "nvidia" not in base_url:
            print("WARNING: OPENAI_API_BASE is not configured for NVIDIA NIM.")
            print("  Please check that OPENAI_API_BASE=https://integrate.api.nvidia.com/v1 in your .env")
        print(f"OK: NVIDIA NIM API key format correct (starts with '{key[:12]}...')")
        return True

    key = os.getenv("GOOGLE_API_KEY", "")

    if not key or key in ("PASTE_YOUR_NEW_KEY_HERE", "your_key_here", "your_google_api_key_here"):
        print("ERROR: GOOGLE_API_KEY is not set in your .env file")
        print()
        print("  Open: .env")
        print("  Set:  GOOGLE_API_KEY=your_actual_key_here")
        print()
        print("  Get a FREE key at: https://aistudio.google.com/app/apikey")
        return False

    if not (key.startswith("AIza") or key.startswith("AQ.")):
        print("ERROR: Your API key format is WRONG.")
        print()
        print(f"  Your key starts with: '{key[:6]}...'")
        print(f"  Expected format:      'AIzaSy...' or 'AQ....' (starts with AIza or AQ.)")
        print()
        print("  Steps to get the correct key:")
        print("  1. Open https://aistudio.google.com/app/apikey in browser")
        print("  2. Sign in with your Google account")
        print("  3. Click 'Create API key' (or use an existing one)")
        print("  4. Click the COPY icon -- key looks like: AQ.XXXXXXX... or AIzaSyXXXXXXX...")
        print("  5. Paste in .env as: GOOGLE_API_KEY=AQ.XXXXXXX...")
        return False

    if len(key) < 20:
        print("ERROR: API key seems too short (may be truncated).")
        print("  Please re-copy the full key from aistudio.google.com/app/apikey")
        return False

    print(f"OK: API key format correct (starts with '{key[:6]}...')")
    return True

if not validate_api_key():
    exit(1)


from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

from jansahayak.agent import root_agent
from jansahayak.config import MODEL_NAME

# -- Rate Limit Config --------------------------------------------------------
# gemini-2.0-flash: 15 RPM free  ->  4s between requests
# gemini-2.5-flash:  5 RPM free  -> 13s between requests
# Groq: free tier has low TPM   -> 25s between requests
# NVIDIA NIM (via openai/):     ->  5s between requests
if "groq" in MODEL_NAME.lower():
    MSG_DELAY_SECONDS = 25
elif "openai" in MODEL_NAME.lower():
    MSG_DELAY_SECONDS = 5
elif "2.0" in MODEL_NAME:
    MSG_DELAY_SECONDS = 4
else:
    MSG_DELAY_SECONDS = 13
MAX_RETRIES = 3

# -- Setup --------------------------------------------------------------------
SESSION_SERVICE = InMemorySessionService()
APP_NAME = "jansahayak_test"


async def run_conversation(messages: list, session_id: str = "test_session_01") -> bool:
    """Run a multi-turn conversation with automatic rate-limit retry."""
    runner = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=SESSION_SERVICE,
    )

    await SESSION_SERVICE.create_session(
        app_name=APP_NAME,
        user_id="test_user",
        session_id=session_id,
    )

    print(f"\n{'='*60}")
    print(f"  Session: {session_id}")
    print(f"{'='*60}\n")

    for i, user_msg in enumerate(messages):
        if i > 0:
            print(f"  [Waiting {MSG_DELAY_SECONDS}s for rate limit...]")
            await asyncio.sleep(MSG_DELAY_SECONDS)

        print(f"USER: {user_msg}")
        print("-" * 50)

        content = types.Content(
            role="user",
            parts=[types.Part(text=user_msg)]
        )

        for attempt in range(MAX_RETRIES):
            try:
                response_text = ""
                async for event in runner.run_async(
                    user_id="test_user",
                    session_id=session_id,
                    new_message=content,
                ):
                    if event.is_final_response() and event.content and event.content.parts:
                        for part in event.content.parts:
                            if hasattr(part, "text") and part.text:
                                response_text += part.text

                print(f"AGENT: {response_text}")
                print()
                break

            except Exception as e:
                err_str = str(e)
                err_lower = err_str.lower()
                is_rate_limit = (
                    "429" in err_str or 
                    "resource_exhausted" in err_lower or 
                    "rate_limit" in err_lower or 
                    "ratelimit" in err_lower or 
                    "rate limit" in err_lower
                )
                if is_rate_limit:
                    match = re.search(r'(?:retry in|try again in) ([\d\.]+)', err_str)
                    wait = int(float(match.group(1))) + 5 if match else 25
                    if attempt < MAX_RETRIES - 1:
                        print(f"  [Rate limit hit. Retrying in {wait}s... attempt {attempt+1}/{MAX_RETRIES}]")
                        await asyncio.sleep(wait)
                    else:
                        print(f"  [Rate limit: max retries exceeded]")
                        return False
                else:
                    raise
    return True


# -- Test Scenarios -----------------------------------------------------------

async def test_direct_query():
    print("\n" + " TEST 1: Direct Scheme Query ".center(60, "="))
    return await run_conversation(
        messages=["What government schemes are available for farmers?"],
        session_id="test_query_mode"
    )


async def test_profile_mode():
    print("\n" + " TEST 2: Profile Mode ".center(60, "="))
    return await run_conversation(
        messages=["I am a 22-year-old OBC student from Punjab with income 1.5 lakh per year. What government schemes am I eligible for?"],
        session_id="test_profile_mode"
    )


async def test_farmer_scenario():
    print("\n" + " TEST 3: Farmer Scenario ".center(60, "="))
    return await run_conversation(
        messages=["I am a 45-year-old farmer from Maharashtra with income 80,000 per year. Show me eligible government schemes."],
        session_id="test_farmer"
    )


async def test_women_schemes():
    print("\n" + " TEST 4: Women Schemes ".center(60, "="))
    return await run_conversation(
        messages=["What government schemes are available specifically for women in India?"],
        session_id="test_women"
    )


# -- Main ---------------------------------------------------------------------
async def main():
    print("\nJanSahayak AI -- Starting Tests")
    print(f"  Model  : {MODEL_NAME}")
    print(f"  Delays : {MSG_DELAY_SECONDS}s between requests (free tier protection)")
    print()
    print("  TIP: Each test sends 1 message to avoid rate limits.")
    print("  TIP: For full multi-turn chat run: adk web jansahayak")
    print()

    tests = [
        ("Direct Query",    test_direct_query),
        ("Profile Mode",    test_profile_mode),
        ("Farmer Scenario", test_farmer_scenario),
        ("Women Schemes",   test_women_schemes),
    ]

    passed = 0
    for idx, (name, test_fn) in enumerate(tests):
        try:
            ok = await test_fn()
            if ok:
                passed += 1
                print(f"  PASS: {name}")
            else:
                print(f"  SKIP: {name} (rate limited)")
        except Exception as e:
            print(f"  FAIL: {name} -- {e}")

        if idx < len(tests) - 1:
            print(f"  [Pausing {MSG_DELAY_SECONDS}s before next test...]")
            await asyncio.sleep(MSG_DELAY_SECONDS)

    print()
    print("=" * 60)
    print(f"Results: {passed}/{len(tests)} passed")
    print()
    if passed > 0:
        print("Agent is working! Launch the full UI with:")
        print("  adk web jansahayak")
        print("  Open: http://localhost:8000")


if __name__ == "__main__":
    asyncio.run(main())
