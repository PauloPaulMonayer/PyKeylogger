# 🕵️ PyKeylogger

A basic, educational Keylogger developed in Python using the `pynput` library.
This tool runs in the background and captures system-wide keystrokes, saving them to a local log file with precise timestamps.

## ⚡ Features
* **System-Wide Monitoring:** Captures keystrokes from any active window (Browser, Notepad, System, etc.).
* **Timestamp Logging:** Every keystroke is saved with an exact date and time.
* **Stealthy Execution:** Runs via terminal/command line.
* **Standard logging:** Uses Python's built-in `logging` module for structured output.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR-USERNAME/PyKeylogger.git](https://github.com/YOUR-USERNAME/PyKeylogger.git)
    cd PyKeylogger
    ```

2.  **Install dependencies:**
    ```bash
    pip install pynput
    ```

## 🚀 Usage

1.  **Run the script:**
    ```bash
    python keylogger.py
    ```
    *(Note: On Windows, run this via cmd/PowerShell for full system access)*.

2.  **Stop logging:**
    Press `Esc` to terminate the program safely.

3.  **View Logs:**
    Open `keylog.txt` to see the captured data.

## ⚠️ Disclaimer
**FOR EDUCATIONAL PURPOSES ONLY.**
This tool is intended for security research and learning how malware interacts with input drivers. Using this tool to capture data from users without their consent is illegal and unethical.