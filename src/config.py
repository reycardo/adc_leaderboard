
from pathlib import Path
from dotenv import load_dotenv
import os

# Constants
BASE_DIR = Path(__file__).resolve().parent

BASE_URL = "https://adventofcode.com/2025"
BASE_DAY_URL = f"{BASE_URL}/day"
load_dotenv()
SESSION_COOKIE = os.getenv("SESSION_COOKIE")
YOUR_LEADERBOARD_ID = 1439540
LEADERBOARD_URL = f"{BASE_URL}/leaderboard/private/view/{YOUR_LEADERBOARD_ID}.json"
SHAREPOINT_PATH = "/Users/ricardo.lopes/Library/CloudStorage/OneDrive-VodafoneGroup/Power_Automate"
DAYS_DIR = "days"

# Headers
HEADERS = {
    "Cookie": f"session={SESSION_COOKIE}",
    "User-Agent": "1439540 Fetch LeaderBoard Automation Script - github.com/reycardo/adc_leaderboard"
}