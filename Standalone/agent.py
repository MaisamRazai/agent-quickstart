# Standalone console client for testing the agent without the web UI.
#
# Before running the sample:
#    pip install -r requirements.txt
#    cp .env.example .env   (then fill in your project endpoint)

import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

endpoint = os.getenv("PROJECT_ENDPOINT")
if not endpoint:
    raise ValueError("PROJECT_ENDPOINT not found in environment variables")

my_agent = os.getenv("AGENT_NAME", "computing-historian")
my_version = os.getenv("AGENT_VERSION", "1")

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

openai_client = project_client.get_openai_client()

# Loop to ask user for prompts until they quit
while True:
    user_input = input("\nEnter your prompt (or 'quit' to exit): ").strip()

    if user_input.lower() == "quit":
        print("Exiting...")
        break

    if not user_input:
        print("Please enter a non-empty prompt.")
        continue

    # Reference the agent to get a response
    response = openai_client.responses.create(
        input=[{"role": "user", "content": user_input}],
        extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
    )

    print(f"Response output: {response.output_text}")
