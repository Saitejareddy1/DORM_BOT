# DORM_BOT

A Python automation script built with **Playwright** that streamlines filling out the Studierendenwerk Paderborn student housing application form (`https://tl1.eu/SWPB/#admission`). Personal data is kept strictly local in an ignored `config.json` file, and the bot pauses before submission so you can review the fields and enter the CAPTCHA manually.

---

## Features
- **Local Configuration Masking:** Reads all personal details from `config.json`, which is excluded from Git via `.gitignore`.
- **Smart Dropdown Matching:** Uses case-insensitive partial matching (`smart_select`) to handle jQuery Mobile dropdowns reliably.
- **Structured Address Filling:** Populates Street, ZIP, and City for both home and termtime addresses by section order (`fill_address_group`).
- **Document Upload:** Automatically attaches your enrollment certificate PDF.
- **Human-in-the-Loop Safety:** Pauses execution after filling the form so you can verify values, solve the security code (CAPTCHA), and submit manually.

---

## Project Structure
```text
DORM_BOT/
├── dorm_bot.py           # Main Playwright automation script
├── config.example.json   # Safe template with placeholder values
├── config.json           # Your local private data (ignored by Git)
├── .gitignore            # Excludes config.json, *.pdf, and Python caches
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

---

## Requirements
- **Python 3.10+** (installed and added to `PATH`)
- **Playwright** (`requirements.txt`)
- **Chromium** browser binary (installed via Playwright)
- Your enrollment certificate as a **PDF** file

---

## Installation & Setup

### 1. Clone the repository
```cmd
git clone [https://github.com/Saitejareddy1/DORM_BOT.git](https://github.com/Saitejareddy1/DORM_BOT.git)
cd DORM_BOT
```

### 2. Install Python dependencies
```cmd
pip install -r requirements.txt
```

### 3. Install the Chromium browser for Playwright
```cmd
python -m playwright install chromium
```
*(Using `python -m playwright` avoids Windows `PATH` issues where the `playwright` command isn't recognized directly.)*

### 4. Create your local configuration
On **Windows (`cmd`)**:
```cmd
copy config.example.json config.json
```
On **macOS / Linux / Git Bash**:
```bash
cp config.example.json config.json
```
Open `config.json` and replace the placeholder values with your real information, including the full path to your enrollment certificate PDF (use double backslashes `\\` on Windows, e.g., `C:\\Users\\Name\\Downloads\\certificate.pdf`).

---

## How to Run

```cmd
python dorm_bot.py
```

1. A Chromium browser window will open and navigate to the Studierendenwerk Paderborn application form.
2. The bot will fill out the rental preferences, personal data, home and termtime addresses, comments, and upload your PDF.
3. **Check the terminal output** if any dropdown prints `Available options`—select that option manually in the browser if needed.
4. Review all fields (especially *Desired rental property*, *Available choices of our student residences*, *ZIP/City*, and *Nationality*).
5. Enter the **Security code (CAPTCHA)** manually and click **Submit**.
6. Press **Enter** in the terminal window to close the browser when you are done.

---

## Privacy & Security
- Never commit `config.json` or any `.pdf` files to GitHub.
- The included `.gitignore` already blocks `config.json`, `*.pdf`, `__pycache__/`, `*.pyc`, `.venv/`, and `venv/`.

---

## Troubleshooting
- **`'playwright' is not recognized`**: Run `python -m playwright install chromium` instead of `playwright install chromium`.
- **`'cp' is not recognized` (Windows `cmd`)**: Use `copy config.example.json config.json`.
- **`config.json not found`**: Make sure you copied `config.example.json` to `config.json` in the same folder as `dorm_bot.py`.
- **`Executable doesn't exist`**: Run `python -m playwright install chromium` to download the browser binary.

---

## License
Distributed under the MIT License. See `LICENSE` for more information.
