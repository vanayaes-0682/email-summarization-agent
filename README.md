# Email Summarization Agent (Hugging Face, Python)

A tool for quickly summarizing long or complex emails using open-source AI.

---

## Quick Start

### 1. One-at-a-Time: `main.py`

- Summarizes a single email per run.
- Great for occasional or manual use.

**How to use:**

python main.py 

- Paste your email when prompted.
- See the summary.
- Script ends; run again to process a new email.

---

### 2. Batch/Multiple: `batch_summarizer.py`

- Summarize as many emails as you want in a single session.
- No need to restart after each summary.

**How to use:**

python batch_summarizer.py

- Paste your first email when prompted, press Enter.
- See the summary.
- Prompt will automatically reappear; keep pasting more emails for new summaries.
- Type `q` or `quit` and press Enter to exit.

---

## Key Features

- Fast local inference (no data leaves your machine)
- Handles any English email text — copy from Outlook, Gmail, webmail, etc.
- Minimal setup, works in professional or home settings

---

## Example

**Input:**
> Hi team, please update the report and send it by Thursday.

**Summary Output:**
> The team will update the report and send it by Thursday.

---

## Prerequisites

- Python 3.7+
- Install dependencies:

pip install transformers


---

## Advanced Options

- Clean your email input for best results — leave out signatures or long reply chains.
- Consider using a different AI model (e.g., `google/pegasus-xsum`) for more accurate summaries based on your specific emails.

---

## Author

Built by Vanessa Escobar, RPA/AI Enthusiast, 2025.
