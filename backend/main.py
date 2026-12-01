
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from harness import ask_recon
app=FastAPI(title="Recon Harness")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
class Ask(BaseModel): request: str
@app.get("/health") 
def health(): return {"ok": True}
@app.get("/pages")
def pages():
    import json, pathlib; return json.loads(pathlib.Path(__file__).parent.parent.joinpath("northwind/pages.json").read_text())
@app.post("/ask")
def ask(body: Ask): return ask_recon(body.request)
if __name__=="__main__":
    import uvicorn; uvicorn.run(app, host="0.0.0.0", port=8000)
