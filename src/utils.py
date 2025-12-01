import requests
from bs4 import BeautifulSoup


def get_daily_title(day, BASE_URL, HEADERS):
    response = requests.get(f"{BASE_URL}/{day}", headers=HEADERS)
    if response.status_code != 200:
        print(f"Failed to fetch day {day} page!")
        print(f"{response.text=}")
        
        return None
    
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h2").text.strip()

    return title.replace("-", "").strip()