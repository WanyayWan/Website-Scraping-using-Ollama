# Website Scraping with Ollama

This project uses Python to send website content to a local Ollama model and generate a short summary.

## Requirements

- Python 3.10+
- Ollama installed and running locally
- A model available in Ollama (for example, `gemma3:1b`)

## Setup

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate the virtual environment:

   On Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start Ollama locally and make sure your model is available.

5. Run the script:

   ```bash
   python test.py
   ```

## Files

- `test.py` - main script that sends a prompt to Ollama
- `requirements.txt` - Python dependencies

## Notes

This project uses the OpenAI Python client with an Ollama-compatible local endpoint.
