import gspread
import os
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# ---------------- AUTH ----------------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDS_PATH = os.path.join(BASE_DIR, "credentials.json")

creds = ServiceAccountCredentials.from_json_keyfile_name(
    CREDS_PATH,
    scope
)

client = gspread.authorize(creds)

# ---------------- SHEET INIT (ONLY ONCE) ----------------
SHEET_ID = "1etezH4fKqC9fGKTKArxqdqEgYArbr-LgO-t4DA01F78"
sheet = client.open_by_key(SHEET_ID).sheet1


# ---------------- LOG FUNCTION ----------------
def log_lead(data, status):

    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        row = [
            data.name,
            data.email,
            data.company,
            data.website,
            timestamp,
            status
        ]

        sheet.append_row(row)

        print("✅ SHEETS LOG SUCCESS")
        return True

    except Exception as e:
        print("❌ GOOGLE SHEETS ERROR:", repr(e))
        return False