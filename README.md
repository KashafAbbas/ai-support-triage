# AI Support Triage Assistant

This project implements an AI-powered support triage assistant that routes user queries and retrieves information from multiple sources.

## Features

- Query routing
- Knowledge base retrieval
- Ticket lookup
- Account lookup
- Ambiguity detection
- Unsupported query handling
- Support priority triage
- Structured decision output

## Setup

1. Clone repository

2. Install dependencies

pip install -r requirements.txt

3. Run the system

python main.py

## Example Queries

What is your refund policy?

Who is assigned to ticket T-2003?

What plan is Acme Corp on?

Which urgent tickets are open?

Check that ticket for me

Are you HIPAA compliant?

## Output Format

Every response returns a structured decision object:

{
 "route": "...",
 "confidence": 0.9,
 "used_sources": [],
 "used_tools": [],
 "needs_clarification": false,
 "final_answer": "..."
}