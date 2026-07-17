#!/usr/bin/env python3
from fastapi import FastAPI
from analyzer import analyze_text

app = FastAPI(title="Agreement Analyzer API")

@app.post("/analyze")
def analyze(text: str):
    findings = analyze_text(text)
    return {"findings": findings, "count": len(findings)}

print("API ready! Run: uvicorn App:app --reload")
