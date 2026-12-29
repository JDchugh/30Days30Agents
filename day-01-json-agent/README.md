# Day 1 — JSON Extraction Agent (`day-01-json-agent`)

## Core Concept
**Strict Output Schemas** using Pydantic v2 and LangChain's `with_structured_output`.

## What This Agent Does
Reads messy unstructured notes (`sample_data/*.txt`) and extracts strictly validated, typed JSON (`MeetingSummary` with nested `ActionItem` objects) using llm.

## Setup & Run

```powershell
# From the repository root (with your .venv activated and .env configured)
pip install -r day-01-json-agent\requirements.txt
python day-01-json-agent\main.py
```

## Key Lesson Learned

We use with_structured_output to tell LLM about the format of the output it should give. This helps us to use the generated output in downstream systems/tools etc.

