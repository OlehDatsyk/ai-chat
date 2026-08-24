# INSTRUCTION.md - Complete Beginner's Guide to Running AI Chat

This guide assumes you have **never used** Python, Git, Visual Studio Code, a terminal, virtual environments, or an API before. Every step is spelled out - nothing is assumed. Just follow the sections in order.

> ⚠️ **Before you do anything else:** if you received this project with an `.env.example` file that already has a real-looking API key filled in (not a placeholder like `sk-your-key-here`), **do not use it**. Go to <https://platform.openai.com/api-keys> and revoke it immediately, then create your own key by following Step 9 below. Never leave a real key inside a file named `.env.example` - that file is meant to be shared/committed, unlike `.env`.

---

## Table of Contents

1. [What This App Does](#1-what-this-app-does)
2. [Installing Python](#2-installing-python)
3. [Installing Git](#3-installing-git)
4. [Installing Visual Studio Code](#4-installing-visual-studio-code)
5. [Required VS Code Extensions](#5-required-vs-code-extensions)
6. [Opening the Project](#6-opening-the-project)
7. [Creating a Virtual Environment](#7-creating-a-virtual-environment)
8. [Activating the Virtual Environment](#8-activating-the-virtual-environment)
9. [Installing Dependencies](#9-installing-dependencies)
10. [Getting an OpenAI API Key](#10-getting-an-openai-api-key)
11. [Creating the .env File](#11-creating-the-env-file)
12. [Running the Application](#12-running-the-application)
13. [Testing the Application](#13-testing-the-application)
14. [Using Every Feature](#14-using-every-feature)
15. [Troubleshooting](#15-troubleshooting)
16. [FAQ](#16-faq)
17. [Common Mistakes](#17-common-mistakes)
18. [Security Recommendations](#18-security-recommendations)
19. [Next Learning Steps](#19-next-learning-steps)

---

## 1. What This App Does

AI Chat is a small website that runs on your own computer. It looks and behaves like ChatGPT: you type a message, the AI's reply streams in word-by-word, and it remembers earlier messages in the conversation. It's built with:

- **Python** - the programming language the "backend" (server) is written in.
- **Flask** - a lightweight Python web framework that serves the webpage and handles your messages.
- **OpenAI's API** - the actual AI model that generates replies (you'll need your own API key, see Step 10).
- **HTML/CSS/JavaScript** - the webpage you see and click around in, in your browser.

You do not need to know how to code to get this running - just to follow instructions carefully.

---

## 2. Installing Python

Python is the language this project is written in. You need version 3.12 or newer.

### Windows
1. Open your browser and go to **https://www.python.org/downloads/**
2. Click the big **Download Python 3.x.x** button.
3. Open the downloaded file to start the installer.
4. **Very important:** on the very first screen, tick the checkbox **"Add python.exe to PATH"** at the bottom before clicking "Install Now." If you skip this, your computer won't know how to find Python later.
5. Click through the installer until it finishes, then close it.
6. Open a **new** Command Prompt (search "cmd" in the Start menu) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.12.4`. If you see an error instead, see [Troubleshooting](#15-troubleshooting).

### macOS
1. Go to **https://www.python.org/downloads/** and download the macOS installer (3.12 or newer).
2. Open the downloaded `.pkg` file and follow the installer prompts (Continue -> Continue -> Install).
3. Open **Terminal** (press `Cmd+Space`, type "Terminal", press Enter) and type:
   ```
   python3 --version
   ```
   You should see something like `Python 3.12.4`.
4. On macOS, always use `python3` and `pip3` (not `python`/`pip`) unless you've set up an alias.

### Linux (Debian/Ubuntu)
Open a terminal and run:
```bash
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip
python3.12 --version
```

---

## 3. Installing Git

Git is a tool for tracking changes to code and is commonly used alongside GitHub. It is **not strictly required** to run this app locally, but it's good practice to install it, especially if you plan to put this project on GitHub later.

### Windows
1. Go to **https://git-scm.com/download/win** - the download should start automatically.
2. Run the installer. The default options are fine for beginners - just keep clicking "Next" and then "Install."
3. Open a new Command Prompt and verify:
   ```
   git --version
   ```

### macOS
1. Open Terminal and type:
   ```
   git --version
   ```
2. If Git isn't installed, macOS will prompt you to install the "Command Line Developer Tools" - click Install and wait for it to finish.
3. Alternatively, if you use Homebrew: `brew install git`

### Linux (Debian/Ubuntu)
```bash
sudo apt install git
git --version
```

---

## 4. Installing Visual Studio Code

Visual Studio Code (VS Code) is a free code editor you'll use to open, view, and run the project.

1. Go to **https://code.visualstudio.com/**
2. Click the big **Download** button for your operating system.
3. Run the installer and accept the default options.
4. Launch VS Code once it's installed.

---

## 5. Required VS Code Extensions

1. In VS Code, click the **Extensions** icon on the left sidebar (it looks like four squares), or press `Ctrl+Shift+X` (Windows/Linux) / `Cmd+Shift+X` (macOS).
2. In the search box, type **Python**.
3. Find the extension published by **Microsoft** (it will say "Python" with a blue icon) and click **Install**.

This extension gives VS Code the ability to understand Python files, detect your virtual environment, and run/debug code with a single click.

---

## 6. Opening the Project

1. Make sure the `ai-chat` project folder is saved somewhere you'll remember, e.g. your `Documents` folder.
2. Open VS Code.
3. Go to **File -> Open Folder...** (on macOS: **File -> Open...**).
4. Select the `ai-chat` folder and click **Select Folder** / **Open**.
5. You should now see the project's files listed in the sidebar on the left: `app.py`, `ai_service.py`, `config.py`, etc.
6. Open the built-in terminal: go to **Terminal -> New Terminal** in the top menu, or press `` Ctrl+` `` (backtick). A terminal panel will open at the bottom, already pointed at your project folder.

**Every command in the rest of this guide is typed into that terminal panel**, unless stated otherwise.

---

## 7. Creating a Virtual Environment

A **virtual environment** is an isolated folder that holds this project's own copy of Python packages, separate from your system-wide Python. This prevents different projects from interfering with each other's dependencies.

**Windows:**
```
python -m venv venv
```

**macOS / Linux:**
```
python3 -m venv venv
```

This creates a new folder called `venv` inside your project. You'll only need to do this once per project.

---

## 8. Activating the Virtual Environment

"Activating" tells your terminal to use the project's isolated Python instead of the system one.

**Windows (Command Prompt or PowerShell):**
```
venv\Scripts\activate
```

**macOS / Linux:**
```
source venv/bin/activate
```

If it worked, you'll see `(venv)` appear at the start of your terminal prompt line. You need to do this **every time** you open a new terminal to work on this project (the provided startup scripts do this for you automatically - see Step 12).

To turn it off later, type `deactivate`.

---

## 9. Installing Dependencies

With `(venv)` showing in your terminal, install the required packages:

```
pip install -r requirements.txt
```

This downloads and installs:
- **Flask** - runs the web server
- **openai** - talks to OpenAI's API
- **python-dotenv** - loads your secret settings from a `.env` file

To confirm everything installed correctly:
```
pip list
```
You should see `Flask`, `openai`, and `python-dotenv` in the output.

---

## 10. Getting an OpenAI API Key

The AI itself is powered by OpenAI, which requires your own account and API key (separate from a ChatGPT Plus subscription).

1. Go to **https://platform.openai.com/** and sign up or log in.
2. Go to **Settings -> Billing** and add a payment method. The API is pay-as-you-go - you're only charged for what you use, and typical testing/chatting costs are small (fractions of a cent to a few cents per message with the default model), but you should set a usage limit if you're cautious.
3. Go to **https://platform.openai.com/api-keys**
4. Click **Create new secret key**, give it a name like `ai-chat-local`, and click **Create**.
5. **Copy the key immediately** - it starts with `sk-` and OpenAI will only show it to you once. If you lose it, you'll need to create a new one.
6. Keep this key private. Treat it like a password.

---

## 11. Creating the .env File

Your project has a file called `.env.example`, which is a *template*. You need to make your own copy called `.env` with your real key in it.

1. In the VS Code terminal, run:

   **Windows:**
   ```
   copy .env.example .env
   ```
   **macOS / Linux:**
   ```
   cp .env.example .env
   ```

2. Open the new `.env` file in VS Code (click it in the file sidebar).
3. Find the line:
   ```
   OPENAI_API_KEY=...
   ```
   Replace whatever is after the `=` sign with your own real key from Step 10, so it looks like:
   ```
   OPENAI_API_KEY=sk-your-real-key-here
   ```
4. Save the file (`Ctrl+S` / `Cmd+S`).

**Other settings you can optionally change in `.env`:**

| Variable | What it does | Default |
|---|---|---|
| `OPENAI_MODEL` | Which AI model to use | `gpt-4o-mini` |
| `OPENAI_TEMPERATURE` | How creative/random replies are (0 = focused, 2 = very random) | `0.7` |
| `OPENAI_MAX_OUTPUT_TOKENS` | Max length of each AI reply | `1024` |
| `SYSTEM_PROMPT` | Instructions given to the AI before every conversation | a helpful-assistant default |
| `MAX_HISTORY_MESSAGES` | How many past messages the AI remembers | `20` |
| `FLASK_SECRET_KEY` | Used to secure your session cookie - change this to any random string | placeholder value |
| `FLASK_PORT` | Which port the app runs on | `8000` |

You can leave all of these at their defaults for your first run.

> 🔒 **Never share your `.env` file or paste its contents anywhere public.** It contains your real API key. The project's `.gitignore` already prevents `.env` from being uploaded if you use Git/GitHub - but that only helps if you never manually paste the key elsewhere.

---

## 12. Running the Application

### Option A - Using the startup scripts (easiest)

- **Windows:** double-click `Start App.bat`
- **macOS:** double-click `Start App (Mac).command`

The script checks that Python is installed, sets up the virtual environment if needed, installs dependencies, checks your `.env` file, and starts the app automatically. A terminal window will open showing status messages.

*(First time running a `.command` file on macOS: right-click it and choose "Open" instead of double-clicking, because macOS blocks unrecognized scripts by default. You'll only need to do this once.)*

### Option B - Manually, from the terminal

With your virtual environment activated (Step 8) and `.env` configured (Step 11), run:

```
python app.py
```
(macOS/Linux: use `python3 app.py` if `python` isn't recognized.)

You should see log output ending with something like:
```
Starting AI Chat on http://127.0.0.1:8000
```

### Opening the app in your browser

Open your web browser and go to:
```
http://127.0.0.1:8000
```

You should see the AI Chat interface. To stop the server, click back into the terminal window and press `Ctrl+C`.

---

## 13. Testing the Application

Once the app is running and open in your browser, try these quick checks:

1. **Basic reply:** type "Hello!" and press Enter. You should see the reply stream in word-by-word.
2. **Memory check:** send "My name is Alex," then send "What's my name?" - the AI should correctly answer "Alex," confirming conversation memory works.
3. **Markdown check:** ask "Show me a Python hello world example" - the reply should render as a nicely formatted, syntax-highlighted code block, not raw text with asterisks/backticks.
4. **Clear chat:** click **Clear chat** - the conversation should disappear from view, and if you refresh the page, it should stay cleared (this confirms the server-side memory was reset too, not just the browser view).
5. **Health check (optional, technical):** visit `http://127.0.0.1:8000/api/health` directly in your browser - you should see a small JSON response like `{"status": "ok", "model": "gpt-4o-mini"}`.

If all of these work, your setup is correct.

---

## 14. Using Every Feature

- **Send a message:** type in the box at the bottom and press `Enter`. Use `Shift+Enter` to add a new line without sending.
- **Streaming replies:** the AI's answer appears progressively as it's generated, like ChatGPT's "typing" effect.
- **Copy a message:** hover over any message bubble and click the **Copy** button to copy its raw text to your clipboard.
- **Clear chat / New Chat:** either the "Clear chat" link under the input box, or "New Chat" in the sidebar, wipes the current conversation (both what you see and what the server remembers).
- **Dark / Light mode:** use the toggle switch at the bottom of the left sidebar.
- **Sidebar info:** shows which AI model and temperature setting are currently active (configured via `.env`).
- **Error messages:** if something goes wrong (e.g. bad API key, rate limit, no internet), a red banner appears at the bottom of the chat explaining the problem - click the `x` to dismiss it.

---

## 15. Troubleshooting

**`'python' is not recognized as an internal or external command` (Windows)**
Python wasn't added to PATH during installation. Reinstall Python and make sure to check "Add python.exe to PATH" on the first installer screen.

**`command not found: python` (macOS/Linux)**
Use `python3` instead of `python`.

**`ModuleNotFoundError: No module named 'flask'` (or `openai`, `dotenv`)**
Your virtual environment isn't activated, or dependencies aren't installed. Run the activate command from Step 8, then `pip install -r requirements.txt` again. Check that your terminal prompt shows `(venv)`.

**`ConfigError: OPENAI_API_KEY is not set`**
You haven't created `.env`, or it's empty/missing that line. Redo Step 11. Make sure the file is named exactly `.env` (not `.env.txt` - some systems hide file extensions, so double check in VS Code's file list, not just File Explorer/Finder).

**`AuthenticationError` / "Incorrect API key provided"**
Your key is wrong, expired, or was revoked. Generate a fresh one (Step 10) and update `.env`. You must restart the app after editing `.env` - it's only read when the app starts.

**"Rate limit exceeded" shown in the chat**
You've hit OpenAI's usage limit for your account. Check <https://platform.openai.com/usage>, wait a bit, or increase your billing limit.

**Port 8000 already in use**
Something else on your computer is using that port (on macOS, this is often the AirPlay Receiver feature). Add `FLASK_PORT=5001` to your `.env` file and restart the app, then visit `http://127.0.0.1:5001` instead.

**Nothing streams / the page just spins forever**
Check the terminal running the app for an error message. Also open your browser's Developer Tools (`F12`), go to the Network tab, and click the `/api/chat` request to see what error it returned.

**VS Code shows the wrong Python / no `(venv)`**
Press `Ctrl+Shift+P` (`Cmd+Shift+P` on macOS), type "Python: Select Interpreter," and choose the one inside your project's `venv` folder.

**I edited `.env` but nothing changed**
Environment variables are only read when the app starts. Stop it (`Ctrl+C`) and start it again.

---

## 16. FAQ

**Do I need to know how to code to use this?**
No - following this guide exactly will get the app running. Understanding the code is only needed if you want to modify it.

**Is this free to use?**
Running the app itself is free. Each message you send uses OpenAI's API, which is pay-as-you-go and typically costs a small fraction of a cent per message with the default model, but you are responsible for any usage charges on your OpenAI account.

**Can other people on the internet use my running app?**
Not by default - it only runs on `127.0.0.1` (your own computer), which nothing outside your machine can reach. It would need to be deployed elsewhere and reconfigured (with authentication added) to be safely accessible to others.

**Where is my conversation history stored?**
In your computer's memory (RAM), tied to a session cookie in your browser, only while the app is running. Restarting the app clears everyone's history.

**Can I change which AI model it uses?**
Yes - edit `OPENAI_MODEL` in your `.env` file (e.g. to `gpt-4o` for a more capable but pricier model) and restart the app.

**What if I close the terminal window?**
The app stops running. Just re-run the startup script (or `python app.py`) to start it again.

---

## 17. Common Mistakes

- Forgetting to activate the virtual environment before running `pip install` or `python app.py` (you won't see `(venv)` in your prompt).
- Naming the environment file `.env.txt` by accident instead of `.env` (check the exact filename in VS Code's sidebar).
- Copying the API key with extra spaces or quotation marks around it - it should just be `OPENAI_API_KEY=sk-...` with nothing else on the line.
- Forgetting to restart the app after changing `.env`.
- Using `python` on macOS/Linux when `python3` is required (or vice versa).
- Sharing or committing your real `.env` file (with your real key) anywhere - always share `.env.example` instead, with a placeholder value.

---

## 18. Security Recommendations

- **Never commit your real `.env` file.** The provided `.gitignore` already excludes it, but double-check before pushing to GitHub.
- **Never put a real API key inside `.env.example`.** That file is meant to be shared publicly as a template - only placeholder values belong there.
- **Treat your API key like a password.** Anyone with it can use your OpenAI account and billing. If you ever accidentally expose it (commit it, paste it in a public chat, etc.), revoke it immediately at <https://platform.openai.com/api-keys> and create a new one.
- **Don't expose this app beyond your own computer** (i.e. don't change `FLASK_HOST` to `0.0.0.0` or deploy it publicly) without first adding authentication and rate limiting - as shipped, anyone who can reach the app can use your API key's quota.
- **Set a monthly spending limit** in your OpenAI account settings so a bug, mistake, or unexpected usage spike can't run up an unlimited bill.
- **Change `FLASK_SECRET_KEY`** away from the default placeholder value if you ever run this somewhere other than your own local machine.

---

## 19. Next Learning Steps

Once you're comfortable running the app, here are natural next things to explore:

1. **Read the code, starting with `app.py`.** It's the entry point and is heavily commented - follow how a message travels from the browser, through Flask, to `ai_service.py`, and back.
2. **Try changing the `SYSTEM_PROMPT`** in `.env` to give the AI a different personality or specialty, and see how replies change.
3. **Learn basic Flask** - official tutorial at <https://flask.palletsprojects.com/>. This app uses routes, sessions, and streaming responses, all core Flask concepts.
4. **Learn Git and GitHub properly** - this lets you save versions of your project and share it. A good starting point: <https://docs.github.com/en/get-started>.
5. **Explore the OpenAI API docs** at <https://platform.openai.com/docs> to understand what else the Responses API can do (e.g. function calling, file/image input).
6. **Read `PROJECT_REVIEW.md`** in this same folder - it lists specific, concrete improvements you could try making to this exact project as practice (e.g. adding tests, adding rate limiting, sanitizing HTML output).
