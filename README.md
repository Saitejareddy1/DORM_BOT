# DORM_BOT — Paderborn Housing Application Bot

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Automation](https://img.shields.io/badge/Automation-Playwright-2EAD33?logo=playwright&logoColor=white)
![Config](https://img.shields.io/badge/Config-JSON-orange?logo=json&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-red)

A lightweight Python automation bot built with **Playwright** that streamlines submitting the Studierendenwerk Paderborn student housing application (`https://tl1.eu/SWPB/#admission`). Instead of manually retyping the same form fields every time, `DORM_BOT` loads your details from a local, Git-ignored `config.json`, handles dynamic jQuery Mobile dropdowns, uploads your enrollment certificate, and pauses cleanly for manual CAPTCHA entry and final submission.

---

## Key Features

- **Local Data Masking:** Keeps all personal information (name, address, phone, email, matriculation notes, and PDF paths) strictly inside `config.json`, which is excluded via `.gitignore`.
- **Smart Dropdown Matching:** Uses case-insensitive partial keyword matching (`smart_select`) to navigate jQuery Mobile `<select>` menus reliably.
- **Structured Address Filling:** Automatically populates Street, ZIP, and City for both home and termtime addresses by section order (`fill_address_group`).
- **Desired Property Selection:** Attempts to open the rental property dropdown and check your preferred room types with short timeouts so the bot never hangs.
- **Automatic PDF Upload:** Attaches your enrollment certificate (`input[type='file']`) directly from your local machine.
- **Human-in-the-Loop Safety:** Pauses execution after filling the form so you can review fields, solve the security code (CAPTCHA), and submit manually.

---

## Architecture

```mermaid
flowchart LR
    A[config.json<br/>Local Private Data] --> B[dorm_bot.py<br/>load_config]
    B --> C[Playwright<br/>Chromium Browser]
    C --> D[SWPB Portal<br/>tl1.eu/SWPB/#admission]
    D --> E[Smart Fill & Dropdowns<br/>+ PDF Upload]
    E --> F[Terminal Pause<br/>Manual Review & CAPTCHA]
    F --> G[Final Submit]
```

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Language & Runtime** | Python 3.10+ |
| **Browser Automation** | `playwright` (Chromium) |
| **Configuration & State** | Local JSON (`config.json` / `config.example.json`) |
| **Target Portal** | Studierendenwerk Paderborn (jQuery Mobile Web Form) |

---

## Project Structure

```text
DORM_BOT/
├── dorm_bot.py           # Main Playwright automation script
├── config.example.json   # Safe template with placeholder values
├── config.json           # Your local private data (ignored by Git)
├── .gitignore            # Excludes config.json, *.pdf, and Python caches
├── requirements.txt      # Python dependencies
├── LICENSE               # MIT License
└── README.md             # Project documentation
```

---

## Complete Setup & Configuration

### Prerequisites
Before you start, make sure you have:
- **Python 3.10+** installed and added to your system `PATH`
- **Git** installed (if cloning the repo)
- Your **enrollment certificate** saved locally as a `.pdf`

### 1. Clone the repository
```cmd
git clone [https://github.com/Saitejareddy1/DORM_BOT.git](https://github.com/Saitejareddy1/DORM_BOT.git)
cd DORM_BOT
```

### 2. Install Python dependencies
```cmd
pip install -r requirements.txt
```

### 3. Install the Chromium browser binary
```cmd
python -m playwright install chromium
```
*(Using `python -m playwright` avoids Windows `PATH` issues where the `playwright` command isn't recognized directly.)*

### 4. Create your local `config.json`
On **Windows (`cmd`)**:
```cmd
copy config.example.json config.json
```
On **macOS / Linux / Git Bash**:
```bash
cp config.example.json config.json
```
Open `config.json` and replace the placeholder values with your real information. On Windows, use double backslashes (`\\`) for your PDF path (for example: `C:\\Users\\Name\\Downloads\\certificate.pdf`).

---

## How to Run

```cmd
python dorm_bot.py
```

1. A Chromium browser window opens and navigates to the Studierendenwerk Paderborn application form.
2. The bot fills out rental preferences, personal data, home/termtime addresses, hints, and uploads your PDF.
3. Check the terminal output if any dropdown prints `Available options`—pick that option manually in the browser if needed.
4. Review all fields (especially *Desired rental property*, *Available choices of our student residences*, *ZIP/City*, and *Nationality*).
5. Enter the **Security code (CAPTCHA)** manually and click **Submit**.
6. Press **Enter** in the terminal window to close the browser when you're done.

---

## Privacy & Security

- Never commit `config.json` or any `.pdf` files to GitHub.
- The included `.gitignore` blocks `config.json`, `*.pdf`, `__pycache__/`, `*.pyc`, `.venv/`, and `venv/`.

---

## Troubleshooting

- **`'playwright' is not recognized`**: Run `python -m playwright install chromium` instead of `playwright install chromium`.
- **`'cp' is not recognized` (Windows `cmd`)**: Use `copy config.example.json config.json`.
- **`config.json not found`**: Ensure `config.json` exists in the same directory as `dorm_bot.py`.
- **`Executable doesn't exist`**: Run `python -m playwright install chromium` to download the browser binary.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.
