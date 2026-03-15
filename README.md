# AI Agent Tooling

A minimal Python-based AI agent scaffolding that uses Google Gemini (`google-genai`) with tool function calls to interact with files and run code in a restricted working directory.

## ✅ What this project does

- Sends user prompts to Gemini using a tool-based function call flow
- Supports secure workspace-scoped helpers:
  - List directory contents
  - Read file content (bounded by max chars)
  - Execute Python files with arguments
  - Write/overwrite files
- Uses a system prompt to guide the model to plan function calls for coding tasks

## 📁 Key files

- `main.py` - CLI entrypoint that takes user prompt and drives the model loop
- `call_function.py` - Maps Gemini tool function calls to local Python implementations
- `prompts.py` - System instruction for the AI agent
- `config.py` - Runtime constants (`WORKING_DIR`, `MAX_ITERS`, `MAX_CHARS`)
- `functions/` - Tool implementation modules and schema declarations

## ⚙️ Setup

```bash
# Create and activate a virtual environment using uv
uv .venv
source .venv/bin/activate

# Install dependencies with uv
uv install
```

Or as a minimal manual fallback:

```bash
pip install google-genai==1.12.1 python-dotenv==1.1.0
```

### Set API key

Create a `.env` file with:

```
GEMINI_API_KEY=your_api_key_here
```

## ▶️ Run the agent

Use:

```bash
uv run main.py "Write a test for calculator code"
```

Add `--verbose` for token/function call debug:

```bash
uv run main.py "Read calculator README and run tests" --verbose
```

Fallback (if not using uv):

```bash
python main.py "Write a test for calculator code"
```


1. `main.py` sends user prompt in `messages`.
2. Gemini can return plain text or function calls.
3. For function calls, `call_function.py` routes to local functions.
4. Function outputs are returned as tool responses and appended to the conversation.
5. Loop repeats until model returns final text or max iterations.

## 🔧 Available tool functions

### `get_files_info(directory=".")`

Lists contents in the working directory and returns file size + directory status.

### `get_file_content(file_path)`

Returns file contents (up to `MAX_CHARS` from `config.py`) for valid files under `WORKING_DIR`.

### `run_python_file(file_path, args=None)`

Executes a Python file in the working directory with optional args.

### `write_file(file_path, content)`

Writes/overwrites a file under `WORKING_DIR` with content.

## 🧪 Tests

Included tests:

- `test_get_file_content.py`
- `test_get_files_info.py`
- `test_run_python_file.py`
- `test_write_file.py`

## 🔐 Security notes

- All tool functions enforce path restrictions to stay within `WORKING_DIR`.
- File read/write/execute is sandboxed to that directory.
- Always avoid storing secrets in-code.

## 📌 Customize

- Update `config.py` to change working directory and limits.
- Update `prompts.py` for custom agent behavior and policy.
- Add new function tools in `functions/` and wire them in `call_function.py`.

## 💡 Example prompt

```
Refactor the calculator module to add a new `divide` function and then run tests.
```

The agent uses tool calls to inspect files, write code, and execute tests in sequence.

---

Made with Python + Google Gemini function calling.
