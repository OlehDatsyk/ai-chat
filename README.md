# AI Chat - Streaming Chat App with the OpenAI Responses API

> **Live demo:** [ai-chat-1h13.onrender.com](https://ai-chat-1h13.onrender.com) · **Repository:** [OlehDatsyk/ai-chat](https://github.com/OlehDatsyk/ai-chat)
>
> Hosted on Render's free plan, so the first visit after a quiet spell can take up to a minute while the service wakes up.

A production-quality, ChatGPT-style chat application built with **Python, Flask, and the
OpenAI Responses API**. It streams answers token-by-token, remembers your conversation,
renders Markdown and code with syntax highlighting, and supports dark/light mode - all
running locally on your machine, opened and run directly from **Visual Studio Code**.

This README is written for **complete beginners**. Follow it top to bottom and you will
go from "nothing installed" to "chat app running in the browser."

---

## Table of Contents

1. [What You're Building](#1-what-youre-building)
2. [Project Structure](#2-project-structure)
3. [Prerequisites](#3-prerequisites)
4. [Step 1 - Install Python](#step-1--install-python)
5. [Step 2 - Install Visual Studio Code](#step-2--install-visual-studio-code)
6. [Step 3 - Open the Project in VS Code](#step-3--open-the-project-in-vs-code)
7. [Step 4 - Create a Virtual Environment](#step-4--create-a-virtual-environment)
8. [Step 5 - Install Dependencies](#step-5--install-dependencies)
9. [Step 6 - Get an OpenAI API Key](#step-6--get-an-openai-api-key)
10. [Step 7 - Create the .env File](#step-7--create-the-env-file)
11. [Step 8 - Run the Application](#step-8--run-the-application)
12. [Using the App](#using-the-app)
13. [Project Architecture](#project-architecture)
14. [Configuration Reference](#configuration-reference)
15. [Common Errors & Solutions](#common-errors--solutions)
16. [Extending the Project](#extending-the-project)
17. [License](#license)

---

## 1. What You're Building

A local web application with:

- ✅ A modern, ChatGPT-style chat interface (HTML5/CSS3/vanilla JavaScript)
- ✅ **Streaming** responses using the OpenAI **Responses API** (the latest OpenAI API for
  conversational/agentic apps)
- ✅ **Conversation memory** - the AI remembers earlier messages in the same session
- ✅ A configurable **system prompt** and **temperature**
- ✅ Markdown rendering + syntax-highlighted code blocks
- ✅ Dark mode / light mode, fully responsive layout
- ✅ Copy-message and clear-chat buttons, loading/typing animations, and clean error handling

You do **not** need any prior Flask or OpenAI API experience - every step below is spelled out.

---

## 2. Project Structure

```
ai-chat/
├── app.py # Flask application (routes, streaming endpoint)
├── ai_service.py # OpenAI Responses API wrapper (streaming logic)
├── config.py # Loads & validates environment variables
├── chat_history.py # In-memory conversation history per session
├── templates/
│   └── index.html # Main chat page (Jinja2 template)
├── static/
│   ├── css/
│   │   └── style.css # All styling (dark/light themes, responsive)
│   └── js/
│       └── script.js # Chat UI logic, streaming fetch, markdown render
├── requirements.txt # Python dependencies
├── .env.example # Template for your environment variables
├── .gitignore
└── README.md # You are here
```

**Why this structure?** Each Python file has a single responsibility:

| File               | Responsibility                                              |
|---------------------|--------------------------------------------------------------|
| `config.py`         | Read & validate settings from environment variables          |
| `chat_history.py`   | Store/retrieve per-session conversation memory                |
| `ai_service.py`     | Talk to OpenAI's Responses API (the *only* file that imports the OpenAI SDK) |
| `app.py`            | HTTP routes - wires the above together, knows nothing about OpenAI directly |

This is a **modular architecture**: you could swap `chat_history.py`'s in-memory store for a
database, or swap OpenAI for another provider in `ai_service.py`, without touching `app.py`.

---

## 3. Prerequisites

You need three things, all free:

1. **Python 3.12 or newer**
2. **Visual Studio Code**
3. **An OpenAI account with API billing enabled** (to get an API key)

The sections below walk through installing each one, even if you've never installed
developer tools before.

---

## Step 1 - Install Python

### Windows

1. Go to <https://www.python.org/downloads/>.
2. Click the **Download Python 3.x.x** button (make sure the version is 3.12 or higher).
3. Run the installer.
4. **Important:** On the first installer screen, check the box **"Add python.exe to PATH"**
   before clicking "Install Now."
5. When it finishes, open a **new** terminal (Command Prompt or PowerShell) and verify:
   ```bash
   python --version
   ```
   You should see something like `Python 3.12.4`.

### macOS

1. Go to <https://www.python.org/downloads/> and download the macOS installer (3.12+).
2. Run the `.pkg` installer and follow the prompts.
3. Open **Terminal** and verify:
   ```bash
   python3 --version
   ```
   (On macOS, use `python3` and `pip3` unless you've aliased them.)

   Alternatively, if you use [Homebrew](https://brew.sh/):
   ```bash
   brew install python@3.12
   ```

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip
python3.12 --version
```

---

## Step 2 - Install Visual Studio Code

1. Go to <https://code.visualstudio.com/>.
2. Download the installer for your operating system and run it (accept the defaults).
3. Launch VS Code once installed.
4. Install the **Python extension** (by Microsoft):
   - Click the Extensions icon in the left sidebar (or press `Ctrl+Shift+X` / `Cmd+Shift+X`).
   - Search for **"Python"**.
   - Click **Install** on the extension published by Microsoft.

This extension gives you Python IntelliSense, debugging, and lets VS Code detect your
virtual environment automatically.

---

## Step 3 - Open the Project in VS Code

1. Extract/save the `ai-chat` folder anywhere on your computer (e.g. `Documents/ai-chat`).
2. Open VS Code.
3. Go to **File -> Open Folder...** (macOS: **File -> Open...**) and select the `ai-chat` folder.
4. Open the integrated terminal: **Terminal -> New Terminal** (or `` Ctrl+` ``).

All commands from this point on are run inside that integrated terminal, from the
`ai-chat` project root.

---

## Step 4 - Create a Virtual Environment

A virtual environment keeps this project's Python packages isolated from your system
Python and other projects - always recommended.

**Windows (Command Prompt / PowerShell):**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, you should see `(venv)` at the start of your terminal prompt. That means
it worked.

> 💡 If VS Code detects the new `venv` folder, it may pop up a notification asking
> "Select the workspace interpreter." Click **Yes**, or manually select it via
> `Ctrl+Shift+P` -> **"Python: Select Interpreter"** -> choose the one containing `venv`.

To deactivate later (when you're done), just run `deactivate`.

---

## Step 5 - Install Dependencies

With the virtual environment **activated**, install the required packages:

```bash
pip install -r requirements.txt
```

This installs:
- **Flask** - the web framework serving the app
- **openai** - the official OpenAI Python SDK (Responses API client)
- **python-dotenv** - loads variables from your `.env` file

Verify the install:
```bash
pip list
```
You should see `Flask`, `openai`, and `python-dotenv` in the list.

---

## Step 6 - Get an OpenAI API Key

1. Go to <https://platform.openai.com/> and sign up or log in.
2. Set up billing: go to **Settings -> Billing** and add a payment method. (The OpenAI API
   is pay-as-you-go; it is a separate product from a ChatGPT Plus subscription.)
3. Go to <https://platform.openai.com/api-keys>.
4. Click **"Create new secret key"**, give it a name (e.g. `ai-chat-local`), and click Create.
5. **Copy the key immediately** - OpenAI only shows it once. It looks like `sk-...`.
6. Store it somewhere safe temporarily (you'll paste it into `.env` in the next step).

> ⚠️ **Never share this key or commit it to GitHub.** Anyone with your key can use your
> OpenAI account and billing. This project's `.gitignore` already excludes `.env` from
> version control to help prevent this.

---

## Step 7 - Create the .env File

1. In the project root, copy `.env.example` to a new file named exactly `.env`:

   **Windows:**
   ```bash
   copy .env.example .env
   ```
   **macOS / Linux:**
   ```bash
   cp .env.example .env
   ```

2. Open `.env` in VS Code and replace the placeholder with your real API key:

   ```
   OPENAI_API_KEY=sk-your-real-key-here
   ```

3. (Optional) Adjust other settings like `OPENAI_MODEL`, `OPENAI_TEMPERATURE`, or
   `SYSTEM_PROMPT` - see [Configuration Reference](#configuration-reference) below.

4. Save the file. `app.py` (via `config.py`) automatically loads `.env` on startup using
   `python-dotenv`, so you never hardcode secrets in source code.

---

## Step 8 - Run the Application

With your virtual environment still activated and `.env` configured, run:

```bash
python app.py
```

You should see log output similar to:

```
2026-07-08 10:00:00 [INFO] __main__: Starting AI Chat on http://127.0.0.1:8000
 * Running on http://127.0.0.1:8000
```

Open your browser and go to:

```
http://127.0.0.1:8000
```

You should see the AI Chat interface. Type a message and press **Enter** - the assistant's
reply will stream in, word by word, just like ChatGPT.

To stop the server, go back to the terminal and press `Ctrl+C`.

### Running from VS Code's "Run" button

Alternatively, open `app.py` in the editor and click the ▶ **Run** button in the top-right
corner (or press `F5` and choose "Python File"). Make sure the selected interpreter (bottom
status bar) is the one inside `venv`.

---

## Using the App

- **Send a message:** type in the input box and press `Enter` (use `Shift+Enter` for a new line).
- **Watch it stream:** the assistant's reply appears incrementally as the model generates it.
- **Copy a reply:** hover over any message and click **Copy**.
- **Clear the conversation:** click **"Clear chat"** below the input box, or **"New Chat"**
  in the sidebar - this clears both the browser view and the server-side memory for your session.
- **Toggle dark/light mode:** use the switch at the bottom of the sidebar.
- **Conversation memory:** the app remembers your last messages (configurable via
  `MAX_HISTORY_MESSAGES`) so follow-up questions have context, e.g.:
  ```
  You: My name is Alex.
  AI:  Nice to meet you, Alex!
  You: What's my name?
  AI:  Your name is Alex.
  ```

---

## Project Architecture

```
Browser (script.js)
   │  fetch POST /api/chat  { message, temperature }
   ▼
Flask app (app.py)
   │  reads/writes session history
   ▼
ChatHistory (chat_history.py)   <- in-memory, per session_id
   │
   ▼
AIService (ai_service.py)
   │  client.responses.stream(model, instructions, input, temperature, ...)
   ▼
OpenAI Responses API
   │  streams response.output_text.delta events
   ▼
AIService yields text chunks
   │
   ▼
app.py wraps each chunk as `data: {"delta": "..."}\n\n` (SSE-style)
   │
   ▼
Browser reads the streaming Response body and renders text incrementally,
converting Markdown -> HTML and syntax-highlighting code blocks.
```

**Key design decisions:**

- **Separation of concerns:** `ai_service.py` is the *only* file that imports the `openai`
  package. If OpenAI ever changes their SDK, or you want to switch providers, you only edit
  one file.
- **Server-held conversation memory:** the browser never sends the full chat history - only
  the newest message. The server looks up history by session ID (`chat_history.py`), builds
  the input list for the Responses API, and stores the new turn once the reply completes.
  This keeps history authoritative and prevents users from tampering with it via the client.
- **Environment-based configuration:** all secrets and tunables (`config.py`) come from
  environment variables, never hardcoded, following the [12-factor app](https://12factor.net/config)
  principle.
- **Type hints & exception handling:** every function has type hints; all OpenAI SDK calls
  are wrapped in specific `except` blocks (`RateLimitError`, `APIConnectionError`,
  `APIStatusError`) that translate SDK exceptions into a single, UI-friendly
  `AIServiceError`.
- **Logging over print():** the app uses Python's `logging` module throughout instead of
  `print()`, so output includes timestamps/levels and can be redirected to files or log
  aggregators in production.

---

## Configuration Reference

All variables live in `.env` (copied from `.env.example`):

| Variable                    | Required | Default                     | Description                                             |
|------------------------------|----------|-------------------------------|-----------------------------------------------------------|
| `OPENAI_API_KEY`             | ✅ Yes    | -                              | Your secret OpenAI API key                                 |
| `OPENAI_MODEL`                | No       | `gpt-4o-mini`                  | Which OpenAI model to use                                   |
| `OPENAI_TEMPERATURE`          | No       | `0.7`                          | Sampling randomness, `0.0`-`2.0`                            |
| `OPENAI_MAX_OUTPUT_TOKENS`    | No       | `1024`                         | Max tokens generated per reply                               |
| `SYSTEM_PROMPT`               | No       | (built-in helpful assistant)   | Instructions sent with every request                         |
| `MAX_HISTORY_MESSAGES`        | No       | `20`                           | How many past turns are kept per session                      |
| `FLASK_SECRET_KEY`            | No       | `dev-secret-key-change-me`     | Used to sign session cookies - set a random value in production |
| `FLASK_DEBUG`                  | No       | `False`                        | Enables Flask's debug/reload mode                              |
| `FLASK_HOST`                   | No       | `127.0.0.1`                    | Interface to bind to                                             |
| `FLASK_PORT`                   | No       | `8000`                         | Port to listen on                                                 |

---

## Common Errors & Solutions

### `ConfigError: OPENAI_API_KEY is not set`
You haven't created `.env`, or it's missing/empty `OPENAI_API_KEY`. Re-check
[Step 7](#step-7--create-the-env-file). Make sure the file is literally named `.env`
(not `.env.txt`) and sits in the project root, next to `app.py`.

### `ModuleNotFoundError: No module named 'flask'` (or `openai`, `dotenv`)
Your virtual environment isn't activated, or dependencies weren't installed.
```bash
# Activate venv first, then:
pip install -r requirements.txt
```
Check the terminal prompt shows `(venv)`.

### `AuthenticationError` / "Incorrect API key provided"
Your API key is invalid, revoked, or has a typo. Generate a new key at
<https://platform.openai.com/api-keys> and update `.env`. Restart the app after editing `.env`
(environment variables are only read at startup).

### `RateLimitError` shown in the chat ("Rate limit exceeded...")
You've hit OpenAI's rate or quota limit. Check your usage/billing at
<https://platform.openai.com/usage>. Wait a moment and try again, or reduce request frequency.

### Port 8000 already in use
Another process (or on macOS, AirPlay Receiver) is using port 8000.
- Change the port: add `FLASK_PORT=5001` to `.env`, then re-run `python app.py`.
- Or stop the other process using that port.

### Nothing streams / the page just spins
- Check the terminal running `python app.py` for a Python traceback.
- Open the browser DevTools console (`F12`) -> Network tab -> click the `/api/chat` request
  to inspect the error.
- Corporate proxies/VPNs sometimes buffer streaming responses - try a different network if
  the reply appears all at once instead of incrementally (functionally it still works, just
  without the live-typing effect).

### `python` command not found (macOS/Linux)
Use `python3` instead of `python`, and `pip3` instead of `pip`. On Windows this is usually
not an issue if Python was installed with "Add to PATH" checked.

### VS Code doesn't show `(venv)` / uses the wrong Python
Press `Ctrl+Shift+P` (`Cmd+Shift+P` on macOS) -> **"Python: Select Interpreter"** -> choose the
interpreter located inside your project's `venv` folder (e.g. `./venv/bin/python` or
`.\venv\Scripts\python.exe`).

### Changes to `.env` don't take effect
Environment variables are loaded once, at process startup. Stop the server (`Ctrl+C`) and run
`python app.py` again after editing `.env`.

---

## Extending the Project

Some natural next steps if you want to keep building:

- **Persistent history:** replace the in-memory dict in `chat_history.py` with Redis or
  SQLite, keeping the same `add_message` / `get_history` / `clear` interface.
- **Multiple conversations:** add a conversation list UI and store multiple thread IDs per
  user instead of a single session-wide history.
- **File uploads / tool calls:** the OpenAI Responses API supports tools (function calling,
  web search, file search) - `ai_service.py` is the place to add a `tools=[...]` parameter.
- **Authentication:** add a login system before exposing this beyond `localhost`.
- **Deployment:** put this behind a production WSGI server (e.g. `gunicorn`) and a reverse
  proxy (e.g. nginx) rather than Flask's built-in dev server, and set `FLASK_DEBUG=False`.

---

## License

This project is provided as an educational template. Use, modify, and adapt it freely for
your own learning or applications.
