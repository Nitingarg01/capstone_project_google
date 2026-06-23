"""
JanSahayak AI — Google Agent Engine Deployment Script
=======================================================
For deploying to Vertex AI Agent Engine (requires GCP billing account).
This is OPTIONAL — for production cloud deployment.

For free local use: just run `adk web jansahayak`

Prerequisites:
  pip install google-cloud-aiplatform[adk]
  gcloud auth application-default login
  gcloud config set project YOUR_PROJECT_ID
"""

import os
import vertexai
from dotenv import load_dotenv

load_dotenv()

# ── Config ─────────────────────────────────────────────────────────────────────
PROJECT_ID   = os.getenv("GOOGLE_CLOUD_PROJECT", "your-gcp-project-id")
LOCATION     = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
STAGING_BUCKET = os.getenv("GCS_STAGING_BUCKET", f"gs://{PROJECT_ID}-jansahayak-staging")

# ── Initialize Vertex AI ───────────────────────────────────────────────────────
vertexai.init(project=PROJECT_ID, location=LOCATION)

from vertexai.preview.reasoning_engines import AdkApp
from vertexai.preview import agent_engines

from jansahayak.agent import root_agent


def deploy_to_agent_engine():
    """Deploy JanSahayak AI to Vertex AI Agent Engine."""
    print("🚀 Deploying JanSahayak AI to Vertex AI Agent Engine...")
    print(f"   Project: {PROJECT_ID}")
    print(f"   Location: {LOCATION}")
    print()

    # Wrap root_agent in AdkApp
    adk_app = AdkApp(agent=root_agent, enable_tracing=True)

    # Deploy
    remote_agent = agent_engines.create(
        agent=adk_app,
        requirements=[
            "google-adk>=1.0.0",
            "google-cloud-aiplatform>=1.95.0",
            "google-generativeai>=0.8.0",
            "python-dotenv>=1.0.0",
            "pydantic>=2.0.0",
            "requests>=2.31.0",
        ],
        display_name="JanSahayak AI",
        description="AI-powered Government Scheme Eligibility Assistant for Indian Citizens",
        gcs_dir=STAGING_BUCKET,
        extra_packages=["./jansahayak"],
    )

    print(f"✅ Deployment successful!")
    print(f"   Resource Name: {remote_agent.resource_name}")
    print(f"   Agent ID: {remote_agent.name}")
    print()
    print("📡 Test your deployed agent:")
    print(f"   response = remote_agent.query(input='What schemes are available for farmers?')")

    return remote_agent


def test_deployed_agent(resource_name: str):
    """Test the deployed agent."""
    from vertexai.preview import agent_engines
    remote_agent = agent_engines.get(resource_name)

    test_queries = [
        "What government schemes are available for farmers?",
        "I am a 22-year-old OBC student from Punjab with income 1.5 lakh. What schemes am I eligible for?",
    ]

    for query in test_queries:
        print(f"\n👤 Query: {query}")
        response = remote_agent.query(input=query)
        print(f"🤖 Response: {response}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "test":
        # Test existing deployment
        resource_name = sys.argv[2] if len(sys.argv) > 2 else input("Enter resource name: ")
        test_deployed_agent(resource_name)
    else:
        # Deploy
        deploy_to_agent_engine()
