import os, sys
BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE_DIR)

import json
import fdb
import gspread
from google.oauth2.service_account import Credentials
from decimal import Decimal
from datetime import datetime, date


# Load config
with open("config.json") as f:
    cfg = json.load(f)

# Firebird
con = fdb.connect(
    dsn=cfg["fdb_path"],
    user=cfg["fdb_user"],
    password=cfg["fdb_password"]
)
cur = con.cursor()
cur.execute(cfg["query"])
rows = cur.fetchall()
headers = [d[0] for d in cur.description]
con.close()

# Convert Firebird types to JSON-serializable types
def convert_value(val):
    if val is None:
        return ""
    elif isinstance(val, (datetime, date)):
        return val.strftime("%Y-%m-%d")
    elif isinstance(val, Decimal):
        return float(val)
    elif isinstance(val, bytes):
        return val.decode('utf-8', errors='ignore')
    else:
        return str(val)

converted_rows = [[convert_value(v) for v in row] for row in rows]

# Google Sheets
scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
creds = Credentials.from_service_account_file(
    "credentials.json", scopes=scopes
)
client = gspread.authorize(creds)
sheet = client.open(cfg["spreadsheet"]).worksheet(cfg["sheet"])

sheet.clear()
sheet.append_row(headers)
if converted_rows:
    sheet.append_rows(converted_rows)
