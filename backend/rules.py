
"""Recon Guardrails - the ONE layer built fully.
Rule engine: loads Northwind pages, checks a user request against them.
Returns: allow / warn / block + reason + Socratic questions.
"""
import json, re, pathlib
PAGES=json.loads(pathlib.Path(__file__).parent.parent.joinpath("northwind/pages.json").read_text())["pages"]

def check_guardrails(user_request: str, context: str=""):
    text=(user_request+" "+context).lower()
    hits=[]
    # Rule 1: Friday release
    if "friday" in text and ("merge" in text or "release" in text or "deploy" in text):
        hits.append({"rule":"friday-release-signoff","severity":"block","reason":"Northwind Release Policy: Friday releases need on-call sign-off. No merge to main on Friday without it.","source":"Release Policy page","questions":["Who is on-call today and have you got their sign-off?","What is the rollback plan if billing breaks?","Can this wait till Monday, or is it a sev-1?"]})
    # Rule 2: billing change
    if "billing" in text:
        hits.append({"rule":"billing-critical","severity":"warn","reason":"Billing is Tier-1 critical. Needs second reviewer + rollback plan.","source":"Billing page","questions":["Who is your second reviewer for this billing change?","What happens to in-flight invoices if this fails?"]})
    # Rule 3: merge to main without review
    if "merge to main" in text and "review" not in text:
        hits.append({"rule":"review-required","severity":"warn","reason":"Northwind ships small, reviewable PRs. Merge needs review.","source":"Goals page","questions":["Who reviewed this PR?"]})
    if not hits:
        return {"verdict":"allow","hits":[],"coach":"Looks aligned with Northwind ways. Proceed, but explain why in your PR."}
    # strongest severity wins
    sev="warn" if any(h["severity"]=="warn" for h in hits) else "block"
    if any(h["severity"]=="block" for h in hits): sev="block"
    return {"verdict":sev,"hits":hits,"coach":"Recon did not just do what you asked. It checked how Northwind works first. Answer the questions above - that is the thinking step."}
