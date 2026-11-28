import os
import sys

import requests
import dotenv

dotenv.load_dotenv()

session_id = os.getenv("SESSION_ID")

year = sys.argv[1]
day = sys.argv[2]
URL = f"https://adventofcode.com/{year}/day/{day}/input"

cookie = {"session": session_id}

page = requests.get(URL, cookies=cookie)

input = page.text

with open("input.txt", "w+") as file:
    file.write(input.rstrip())
