# 🖥️ Computing History Agent

A web-based chat client for a **Computing History AI agent** published in **Microsoft Foundry**. Ask anything about the history of computing — from the abacus to the AI era — through a clean Flask-powered chat interface.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft%20Foundry-Agent-0078D4?logo=microsoftazure&logoColor=white)

---

## ✨ Features

- 💬 **Chat interface** — simple web UI for conversing with the agent
- 🧠 **Conversation memory** — keeps the last 3 exchanges for contextual follow-up questions
- 🔐 **Azure authentication** — uses `DefaultAzureCredential`, no API keys stored in code
- 📝 **Safe markdown rendering** — agent responses are rendered as HTML and sanitized with Bleach to prevent XSS
- 🔄 **Reset conversation** — clear history and start fresh anytime

## 🏗️ How It Works

```
┌──────────┐      ┌───────────────┐      ┌─────────────────────┐
│ Browser   │ ───► │ Flask app     │ ───► │ Microsoft Foundry   │
│ (chat UI) │ ◄─── │ (app.py)      │ ◄─── │ agent (Responses    │
└──────────┘      └───────────────┘      │ API)                │
                                          └─────────────────────┘
```

1. The browser posts your message to the Flask `/chat` endpoint.
2. `AgentClient` forwards it (with recent history) to the Foundry agent via the OpenAI Responses API, authenticated with Azure credentials.
3. The response is converted from markdown to sanitized HTML and displayed in the chat.

## 📁 Project Structure

```
agent-quickstart/
├── LICENSE
├── Standalone/
│   ├── agent.py            # Console client for quick agent testing (no web UI)
│   ├── requirements.txt    # Standalone client dependencies
│   └── .env.example        # Environment template — copy to .env
└── computer-history-client/
    ├── app.py              # Flask app: routes, markdown rendering, sanitization
    ├── agent_client.py     # Foundry agent client: auth, messaging, history
    ├── requirements.txt    # Python dependencies
    ├── Dockerfile          # Production container image (gunicorn)
    ├── templates/          # HTML templates (chat UI)
    ├── static/             # CSS / JavaScript assets
    ├── .env.example        # Environment template — copy to .env
    └── .env                # Your agent endpoint (not committed)
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- An **agent published in Microsoft Foundry** with its Responses API endpoint
- **Azure CLI** (or another credential source supported by `DefaultAzureCredential`)

### 1. Clone and set up a virtual environment

```bash
git clone <your-repo-url>
cd agent-quickstart

python -m venv agent
# Windows
agent\Scripts\activate
# macOS / Linux
source agent/bin/activate
```

### 2. Install dependencies

```bash
cd computer-history-client
pip install -r requirements.txt
```

### 3. Configure your environment

Copy the template and fill in your endpoint:

```bash
cp .env.example .env
```

```env
AGENT_ENDPOINT=<your-foundry-agent-responses-endpoint>
```

### 4. Sign in to Azure

```bash
az login
```

### 5. Run the app

```bash
python app.py
```

Open **http://localhost:5000** and start chatting! 🎉

## 🧪 Standalone Console Client

For quick agent testing without the web UI, use the console client in
`Standalone/`:

```bash
cd Standalone
pip install -r requirements.txt
cp .env.example .env   # fill in your PROJECT_ENDPOINT
az login
python agent.py
```

Type prompts at the console; enter `quit` to exit.

## ☁️ Deployment

The dev server (`python app.py`) is for local use only. For production, the app
ships with **gunicorn** and a **Dockerfile**.

### Run with gunicorn (Linux)

```bash
gunicorn --bind 0.0.0.0:5000 --workers 2 app:app
```

### Run with Docker

```bash
cd computer-history-client
docker build -t computing-history-agent .
docker run -p 5000:5000 -e AGENT_ENDPOINT=<your-endpoint> computing-history-agent
```

### Deploy to Azure App Service

Because authentication uses `DefaultAzureCredential`, the app works seamlessly
with **managed identity** in Azure — no secrets to manage:

1. Create an App Service (Python 3.12) or deploy the container image.
2. Enable a **system-assigned managed identity** on the app.
3. Grant that identity access to your Foundry project (e.g. the
   **Azure AI User** role).
4. Set the `AGENT_ENDPOINT` app setting.
5. Set the startup command: `gunicorn --bind 0.0.0.0:$PORT app:app`

The port is configurable via the `PORT` environment variable.

## 🛡️ Security Notes

- Secrets live in `.env`, which is excluded by `.gitignore` — never commit it.
- Authentication uses Azure identity tokens rather than hardcoded API keys.
- All agent output is sanitized (allow-listed tags/attributes) before rendering, and external links open with `rel="noopener noreferrer"`.
- User messages are validated and capped at 10,000 characters.

## 📚 Tech Stack

| Layer | Technology |
|-------|-----------|
| Web framework | [Flask](https://flask.palletsprojects.com/) |
| Agent platform | [Microsoft Foundry](https://ai.azure.com/) (OpenAI Responses API) |
| Authentication | [azure-identity](https://pypi.org/project/azure-identity/) (`DefaultAzureCredential`) |
| Rendering | [Markdown](https://pypi.org/project/Markdown/) + [Bleach](https://pypi.org/project/bleach/) sanitization |

## 📄 License

Licensed under the [MIT License](LICENSE). Feel free to adapt it for your own agents.
