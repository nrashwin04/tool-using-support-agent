# Tool-Using Support Agent POC

A Python proof of concept for a support agent that looks up tickets, searches troubleshooting and policy documents, and drafts responses for a support person to review. Northstar WiFi is a fictional company used for this demo; all tickets and company documents are synthetic.

## What it demonstrates

- Looking up a ticket and its linked order in SQLite
- Searching local Markdown documents with simple keyword matching
- Drafting replies that cite document source IDs
- Flagging unsupported questions and conflicting warranty policies for human review
- A terminal approval prompt; the demo does not send messages or approve replacements

## Requirements

- Python 3
- An OpenAI API key with API access for the selected organization

## Setup

From PowerShell in the project folder, create a virtual environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Set `OPENAI_API_KEY` as a Windows user environment variable, then reopen PowerShell. Keep the key out of Python files and GitHub. The `.gitignore` excludes local keys, the virtual environment, Python cache files, and database files.

## Run

Create the SQLite tables and load the synthetic sample records:

```powershell
.\.venv\Scripts\python.exe .\database.py
.\.venv\Scripts\python.exe .\seed_demo_data.py
```

Start the support agent:

```powershell
.\.venv\Scripts\python.exe .\agent.py
```

Enter `TIC-001`, `TIC-002`, or `TIC-003` when prompted. The final approval prompt only records a choice in the terminal; no customer message is sent.

## Demo tickets

- `TIC-001`: Troubleshooting a router with power but no internet
- `TIC-002`: A blinking red status light that the available guides do not explain
- `TIC-003`: A warranty question with conflicting 12-month and 24-month policy documents

## Limitations

This is a learning and presentation POC using synthetic data, not a production support system. Search is keyword-based, model wording can vary, and a human must review the response and resolve policy conflicts.
