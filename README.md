# Gemini Agent Experiment

A simple AI agent prototype that uses the Google Gemini API to answer prompts and perform local helper functions.

The project integrates a chat loop in `main.py` with tool-enabled function calls for:
- listing files and directories
- reading file contents
- executing Python files
- writing files

## Requirements

- Python 3.13+
- `google-genai==1.12.1`
- `python-dotenv==1.1.0`

Install the dependencies with:

```bash
python -m pip install google-genai==1.12.1 python-dotenv==1.1.0
```

## Setup

1. Create a `.env` file in the project root.
2. Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

Run the agent with a prompt:

```bash
python main.py "Give me information about calculator/pkg/calculator.py"
```

Enable verbose output for function call details:

```bash
python main.py "Read calculator/main.py" --verbose
```

## Project structure

- `main.py`: chatbot entry point and Gemini API integration
- `prompts.py`: system prompt instructions for tool planning
- `functions/`: local tools used by the AI agent
  - `get_files_info.py`
  - `get_file_content.py`
  - `run_python_file.py`
  - `write_file.py`
- `calculator/`: sample workspace used by the tool functions
- `test_*.py`: unit tests for function behavior

## Notes

The agent automatically injects a working directory for tool execution. All function calls use `./calculator` as the sandboxed root.

## Tests

Run tests with:

```bash
python -m pytest
```
