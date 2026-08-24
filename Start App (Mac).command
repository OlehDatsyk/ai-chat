#!/bin/bash
# AI Chat - macOS Startup Script
# Double-click this file in Finder to set up and launch the app.
# (First run: right-click -> "Open" instead of double-clicking, since
#  macOS blocks unrecognized scripts by default the first time.)

set -u

# ----------------------------------------------------------------------
# 0. Colors for readable status messages.
# ----------------------------------------------------------------------
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

info()  { echo -e "${GREEN}[OK]${NC} $1"; }
warn()  { echo -e "${YELLOW}[WARNING]${NC} $1"; }
error() { echo -e "${RED}[ERROR]${NC} $1"; }

fail_and_wait() {
    echo ""
    error "Setup did not complete successfully."
    echo "Review the messages above, fix the issue, then double-click this file again."
    echo ""
    echo "Press Enter to close this window..."
    read -r
    exit 1
}

echo "============================================================"
echo "  AI Chat - macOS Startup Script (Was made by Oleh Datsyk)"
echo "============================================================"
echo ""

# ----------------------------------------------------------------------
# 1. Move to the folder this script lives in, so it works no matter
#    where the project folder is located on your computer.
# ----------------------------------------------------------------------
cd "$(dirname "$0")" || fail_and_wait
echo "Working directory: $(pwd)"
echo ""

# ----------------------------------------------------------------------
# 2. Verify Python is installed and reachable (prefer python3).
# ----------------------------------------------------------------------
echo "[1/6] Checking for Python..."
PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
fi

if [ -z "$PYTHON_BIN" ]; then
    error "Python was not found on your system."
    echo ""
    echo "  1. Download Python from https://www.python.org/downloads/"
    echo "  2. Run the installer and follow the prompts."
    echo "  3. Restart this script after installing."
    echo ""
    fail_and_wait
fi

PY_VERSION=$("$PYTHON_BIN" --version 2>&1)
info "Found $PY_VERSION (using '$PYTHON_BIN')"
echo ""

# ----------------------------------------------------------------------
# 3. Create the virtual environment if it doesn't already exist.
# ----------------------------------------------------------------------
echo "[2/6] Checking virtual environment..."
if [ ! -f "venv/bin/activate" ]; then
    echo "No virtual environment found. Creating one now, this may take a moment..."
    "$PYTHON_BIN" -m venv venv
    if [ $? -ne 0 ]; then
        error "Failed to create the virtual environment."
        fail_and_wait
    fi
    info "Virtual environment created."
else
    info "Virtual environment already exists."
fi
echo ""

# ----------------------------------------------------------------------
# 4. Activate the virtual environment.
# ----------------------------------------------------------------------
echo "[3/6] Activating virtual environment..."
# shellcheck disable=SC1091
source "venv/bin/activate"
if [ $? -ne 0 ]; then
    error "Failed to activate the virtual environment."
    fail_and_wait
fi
info "Virtual environment active."
echo ""

# ----------------------------------------------------------------------
# 5. Install / update dependencies.
# ----------------------------------------------------------------------
echo "[4/6] Installing dependencies from requirements.txt..."
python -m pip install --upgrade pip >/dev/null 2>&1
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    error "Failed to install one or more dependencies. Check your internet connection."
    fail_and_wait
fi
info "Dependencies are installed and up to date."
echo ""

# ----------------------------------------------------------------------
# 6. Verify the .env file exists; offer to create it if missing.
# ----------------------------------------------------------------------
echo "[5/6] Checking for .env configuration file..."
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        echo "No .env file found. Creating one from .env.example..."
        cp ".env.example" ".env"
        echo ""
        warn "A new .env file was created for you."
        echo "  Open it in a text editor or VS Code and set your real"
        echo "  OPENAI_API_KEY value before continuing."
        echo "  (See INSTRUCTION.md, Step 10-11, if you don't have a key yet.)"
        echo ""
        echo "Press Enter once you've updated .env, to continue..."
        read -r
    else
        error "No .env or .env.example file found. Cannot continue."
        fail_and_wait
    fi
else
    info ".env file found."
fi
echo ""

if ! grep -q "OPENAI_API_KEY=" ".env" 2>/dev/null; then
    warn "Could not find OPENAI_API_KEY in your .env file."
    echo "  The app will show an error until this is set. See INSTRUCTION.md."
    echo ""
fi

# ----------------------------------------------------------------------
# 7. Launch the application.
# ----------------------------------------------------------------------
echo "[6/6] Starting AI Chat..."
echo ""
echo "============================================"
echo "  The app will open at: http://127.0.0.1:8000"
echo "  Press CTRL+C in this window to stop it."
echo "============================================"
echo ""

python app.py
APP_EXIT_CODE=$?

echo ""
echo "============================================"
echo "  AI Chat has stopped (exit code: $APP_EXIT_CODE)."
echo "============================================"
echo "Press Enter to close this window..."
read -r
exit 0
