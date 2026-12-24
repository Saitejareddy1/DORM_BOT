from playwright.sync_api import sync_playwright

URL = "https://tl1.eu/SWPB/#admission"

DATA = {
    "location_of_university": "Paderborn",
    "university_keywords": ["Universität Paderborn", "University of Paderborn", "Paderborn"],
    "move_in_keywords": ["immediately", "sofort", "as soon as possible", "01.01", "01.02"],
    "max_cost": "350",
    "last_name": "Bobba",
    "first_name": "Saiteija Reddy",
    "dob": "2002-04-25",
    "sex": "Male",
    "family_status": "single",
    "children": "0",
    "nationality_keywords": ["India", "Indian"],
    "email": "bobbasaitejareddy.2002@gmail.com",
    # Home address (India)
    "home_street": "G4 Kukatpally",
    "home_zip": "500072",
    "home_city": "Hyderabad, Telangana",
    "home_country": "India",
    "home_phone": "",
    "mobile_phone": "+491791599867",
    # Address during the semester / termtime (Germany)
    "term_street": "Heiersmauer 5",
    "term_zip": "33098",
    "term_city": "Paderborn",
    "term_country": "Germany",
    "term_phone": "+491791599867",
    # Enrollment certificate PDF
    "picture_path": r"C:\Users\Admin\Downloads\STSIMmatrikulationsbesch (3).pdf",
    # Hints / comment
    "hints": (
        "Dear Studierendenwerk Paderborn team,\n\n"
        "I am a Master's student in Computer Engineering (Matriculation No. 4064434). "
        "I had to travel to India for the past three months due to the passing of my father. "
        "During this time, my previous housing contract ended. I am currently staying temporarily "
        "with a friend and have no permanent accommodation.\n\n"
        "I urgently need a room immediately, or at the latest by the beginning of February. "
        "I would be very grateful for any assistance you can offer.\n\n"
        "Best regards,\nSaiteija Reddy Bobba"
    ),
}

DESIRED_PROPERTIES = [
    "Single apartment",
    "Single apartment (small)",
    "Single room in a 2-person shared apartment",
    "Single room with shared kitchen",
    "Room in a shared apartment",
]


def smart_select(page, label_text, keywords):
    """Selects an option by partial case-insensitive match on jQuery Mobile dropdowns."""
    if isinstance(keywords, str):
        keywords = [keywords]
    try:
        select = page.get_by_label(label_text, exact=False).first
        options = select.locator("option").all_text_contents()
        for kw in keywords:
            for opt in options:
                if kw.lower() in opt.lower() and "please choose" not in opt.lower():
                    select.select_option(label=opt, force=True, timeout=3000)
                    print(f"Selected '{opt}' for '{label_text}'")
                    return
        print(f"Could not match '{label_text}'. Available options: {options[:10]}")
    except Exception as e:
        print(f"Skipping dropdown '{label_text}': {e}")


def safe_fill(page, label_text, value):
    if not value:
        return
    try:
        field = page.get_by_label(label_text, exact=False).first
        field.fill(value, timeout=3000)
    except Exception as e:
        print(f"Skipping field '{label_text}': {e}")


def fill_address_group(page, section_heading, street, zip_code, city):
    """Fills Street, ZIP, and City using input order inside the section."""
    try:
        fieldset = page.locator("fieldset", has_text=section_heading).first
        inputs = fieldset.locator("input[type='text']")
        if inputs.count() >= 3:
            inputs.nth(0).fill(street, timeout=3000)
            inputs.nth(1).fill(zip_code, timeout=3000)
            inputs.nth(2).fill(city, timeout=3000)
            print(f"Filled {section_heading} (Street, ZIP, City)")
        else:
            print(f"Found {inputs.count()} text inputs in '{section_heading}' — check manually.")
    except Exception as e:
        print(f"Skipping address group '{section_heading}': {e}")


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL)
        page.wait_for_load_state("networkidle")

        # --- Data about the rental property ---
        smart_select(page, "Location of University", [DATA["location_of_university"]])
        page.wait_for_timeout(1500)

        # Desired rental property checkboxes
        try:
            page.get_by_text("Desired rental property", exact=False).first.click(timeout=3000)
            page.wait_for_timeout(500)
        except Exception:
            pass

        for prop in DESIRED_PROPERTIES:
            try:
                page.get_by_text(prop, exact=True).first.click(force=True, timeout=3000)
            except Exception:
                pass

        smart_select(page, "University*", DATA["university_keywords"])
        smart_select(page, "Desired move-in date", DATA["move_in_keywords"])
        safe_fill(page, "Max. amount of costs", DATA["max_cost"])

        # --- Personal data ---
        try:
            personal_fs = page.locator("fieldset", has_text="Personal data").first
            personal_inputs = personal_fs.locator("input[type='text']")
            personal_inputs.nth(0).fill(DATA["last_name"], timeout=3000)   # name*
            personal_inputs.nth(1).fill(DATA["first_name"], timeout=3000)  # First name*
        except Exception as e:
            print(f"Fallback for name fields: {e}")
            safe_fill(page, "name", DATA["last_name"])
            safe_fill(page, "First name", DATA["first_name"])

        safe_fill(page, "Date of birth", DATA["dob"])

        try:
            page.get_by_text(DATA["sex"], exact=True).first.click(force=True, timeout=3000)
        except Exception:
            pass

        smart_select(page, "Family Status", [DATA["family_status"]])
        safe_fill(page, "Number of children", DATA["children"])
        smart_select(page, "Nationality", DATA["nationality_keywords"])
        safe_fill(page, "Email address", DATA["email"])
        safe_fill(page, "Repeat email", DATA["email"])

        # --- Home address (India) ---
        fill_address_group(
            page, "Home address",
            DATA["home_street"], DATA["home_zip"], DATA["home_city"]
        )
        smart_select(page, "Home country", [DATA["home_country"]])
        safe_fill(page, "Mobile phone", DATA["mobile_phone"])

        # --- Address during the semester (Germany) ---
        fill_address_group(
            page, "Address during the semester",
            DATA["term_street"], DATA["term_zip"], DATA["term_city"]
        )
        smart_select(page, "Country (termtime)", [DATA["term_country"]])
        safe_fill(page, "Phone No (termtime)", DATA["term_phone"])

        # --- Upload documents ---
        try:
            page.locator("input[type='file']").first.set_input_files(DATA["picture_path"], timeout=5000)
        except Exception as e:
            print(f"Could not upload document: {e}")

        # --- Hints ---
        try:
            page.locator("textarea").first.fill(DATA["hints"], timeout=3000)
        except Exception as e:
            print(f"Could not fill Hints: {e}")

        # --- Confirmation checkbox ---
        try:
            page.get_by_text("I hereby confirm", exact=False).first.click(force=True, timeout=3000)
        except Exception:
            pass

        print("\nForm filled!")
        print("1. Check the terminal output above if any dropdown printed 'Available options'.")
        print("2. Select 'Available choices of our student residences' if needed, enter the Security code, and Submit.")
        input("\nPress Enter here after you're done to close the browser...")
        browser.close()


if __name__ == "__main__":
    run()