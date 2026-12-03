# Call Me Alert — Proactive Commitment & Callback Orchestration

An AI-powered **Call Me Alert** assistant built inside the **Google ecosystem** (**Gemini Enterprise + Google Workspace**) that closes the gap between conversational callback commitments in **Gmail** and scheduled **Google Calendar + Google Meet** invites—with strict **Human-in-the-Loop (HITL)** guardrails.

## Project Structure

- `app/` — FastAPI backend, single-call Gemini extractor (`https://genailab.tcs.in/v1` LiteLLM + deterministic offline fallback), Workflow 1 (Ingest/Detect/Alert), Workflow 2 (Out-of-Band Calendar Sync & SLA Escalation), and synthetic Workspace store.
- `static/` — Google Workspace Console UI (Gmail Collaborative Inbox, Google Chat Card v2 HITL Space + Manager Space, Google Calendar + Meet, 4-tab Google Sheets Ledger, and Architecture Flow).
- `google_workspace_bundle/` — Ready-to-deploy **Google Apps Script** (`Code.gs`, `appsscript.json`), **MCP Server** (`mcp_server.py`), **Gemini Enterprise Workflow Blueprint** (`gemini_enterprise_workflow.json`), and **Prompts** (`PROMPTS.md`).
- `docs/` — [Architecture & Decision Flow](docs/ARCHITECTURE.md) and [Jury Demo Script](docs/DEMO_SCRIPT.md).
- `tests/` — Automated `unittest` suite covering all 3 Minimum Acceptance Criteria and all edge cases.

## Quick Start (VS Code + Kilo Code)

1. Open `Y:\Hackathon\ALPHABET\Ahmedabad - 19 Teams\Team 12\Dev\call-me-alert` in **VS Code**.
2. Configure **Kilo Code** (`Settings > Kilo Code > Model Provider > LiteLLM`, Endpoint `https://genailab.tcs.in`, and your Team 12 key). `.kilocode/mcp.json` is pre-configured to expose the `call-me-alert` MCP server.
3. Verify `.env` (copied from `.env.example`) has your `LITELLM_API_KEY` and `GEMINI_MODEL=gemini-2.5-flash`.
4. Run the application:
   ```bash
   python run.py
   ```
5. Open `http://127.0.0.1:8080`.

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```
