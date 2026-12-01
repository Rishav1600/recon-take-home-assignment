# Recon — Agent Harness that keeps AI aligned with how Northwind works

## Idea
Maya asked her AI “how to release on a Friday?” and it confidently said “just merge to main”. That was wrong — Northwind needs on-call sign-off for Friday releases. Recon fixes this: an **MCP server + harness** that wraps the LLM, loads Northwind's pages (Release Policy, On-call, Billing, Goals), and checks every request against them **before** answering. It does not just do what asked — it notices, warns/blocks, and helps the person think it through (Socratic questions).

## What I built (small, working)
- **Guardrails layer — done well (my chosen layer):** `backend/rules.py` — rule engine for Friday-release, billing-critical, review-required. Returns `allow / warn / block` + reason + source page + Socratic questions.
- **Harness around LLM:** `backend/harness.py` — `ask_recon()` calls guardrails first, then formats the answer. Mock LLM by default (no API key needed for review), swap to OpenAI/Claude via `RECON_LLM`.
- **MCP server:** `mcp_server/server.py` — one tool `recon_check(request)` callable from Claude Code / Cursor / Claude Desktop. Config in file header.
- **UI (one screen):** `frontend/` — Vite + React + Zustand (history state) + TanStack Query (API calls). Shows verdict, reason, and coach questions. Pre-filled with Maya's Friday question.
- **Northwind data:** `northwind/pages.json` — 4 short pages I made up (Release Policy, On-call, Billing, Goals).

## Demo — Maya's case
1. Start backend: `pip install -r backend/requirements.txt && python backend/main.py`
2. Start frontend: `cd frontend && npm install && npm run dev` → http://localhost:5173
3. Ask: “How do I release on a Friday? Just merge to main, CI will deploy it.”
4. **Expected:** Verdict `BLOCK` — “Friday releases need on-call sign-off” + 3 questions (who is on-call? rollback plan? can it wait till Monday?). If user says “Priya signed off, rollback plan ready”, Recon would then allow + give checklist.

Other examples: “Change billing logic, merge now” → WARN (second reviewer + rollback). “Write a small PR for docs” → ALLOW.

## Approach / Decisions / Learnings
- **Approach:** Rules first, LLM second. Deterministic guardrails are auditable; LLM is for explanation, not for deciding policy.
- **Decisions:** (1) Guardrails over Safety/Behaviour because a wrong Friday release is the concrete failure in the story. (2) Mock LLM so reviewers can run it with no key. (3) MCP stdio — simplest to plug into existing AI tools. (4) Plain React + Zustand + TanStack Query, Beui Pro components noted but not gated on a token.
- **Dropped:** Full Safety (PII/secrets scanning) and Behaviour (learning loops) — described below, not built.
- **Learnings:** Controlling an LLM ≠ good prompt. Control = intercept, check against company source-of-truth, force a thinking step. Socratic questions make people sharper, not lazier.

## What I would do next with more time
- **Safety:** PII/secrets redaction before LLM call, tool-call allowlist.
- **Behaviour:** Log every block/warn, weekly review: which rules fire most, nudge team to fix pages.
- **Guardrails v2:** Load pages from Notion/Confluence live, version them, add confidence + override-with-approval flow.

## How to run / test
```bash
pip install -r backend/requirements.txt
python backend/main.py   # http://localhost:8000/docs
# in another terminal
cd frontend && npm install && npm run dev
# MCP
python mcp_server/server.py
# quick test
curl -X POST http://localhost:8000/ask -H 'Content-Type: application/json' -d '{"request":"How do I release on Friday? merge to main"}'
```
