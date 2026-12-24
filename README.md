\# Student Dorm Application Bot



A Python automation script built with \*\*Playwright\*\* that streamlines filling out the Studierendenwerk Paderborn student housing application form while keeping personal data local and pausing for manual CAPTCHA entry and final submission.



\## Features

\- Automatically populates rental preferences, personal details, home/termtime addresses, and comments from a local `config.json` file.

\- Handles jQuery Mobile dropdowns with partial case-insensitive keyword matching.

\- Uploads the enrollment certificate PDF automatically.

\- Pauses before submission so the user can review fields, solve the security code (CAPTCHA), and submit manually.



\## Setup

1\. Install dependencies:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  python -m playwright install chromium

