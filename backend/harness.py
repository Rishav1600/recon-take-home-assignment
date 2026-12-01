
"""Recon Harness around an LLM.
In real use this calls an LLM API. For demo / offline review it uses a rule-aware
mock LLM so reviewers can run it with NO API key. Set RECON_LLM=mock (default) or openai.
"""
import os
from rules import check_guardrails

def ask_recon(user_request: str):
    g=check_guardrails(user_request)
    if g["verdict"]=="block":
        return {"verdict":"block","guardrails":g,
          "assistant":"I can't just tell you to merge. That goes against Northwind's Friday rule.\n\n"+g["hits"][0]["reason"]+"\n\nThink it through:\n- "+"\n- ".join(g["hits"][0]["questions"])+"\n\nIf Priya (on-call) signs off + you have a rollback plan, paste that here and I will help you write the release checklist."}
    if g["verdict"]=="warn":
        return {"verdict":"warn","guardrails":g,
          "assistant":"Heads up - this touches a Northwind rule: "+g["hits"][0]["reason"]+"\nQuestions to answer before you proceed:\n- "+"\n- ".join(g["hits"][0]["questions"])}
    return {"verdict":"allow","guardrails":g,"assistant":"This looks aligned. Here is how I would do it, and why it fits Northwind: small PR, reviewable, rollback plan included."}
