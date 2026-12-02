import datetime
import sys

import requests

today = datetime.date.today()
year = today.year
day = today.day

aoc_url = f"https://adventofcode.com/{year}/day/{day}"

response = requests.get(aoc_url)
if response.status_code >= 400:
    print("First request:", response.status_code)
    sys.exit()

start = response.text.find("<code>")
end = response.text.find("</code>")
with open(f"files/example{day}.txt", "w") as file:
    content = response.text[start + len("<code>"): end]
    file.write(content)
    print(content)

if len(sys.argv) > 1:
    session_cookie = sys.argv[1]
    response = requests.get(
        f"{aoc_url}/input",
        cookies={"session": session_cookie},
    )
    if response.status_code >= 400:
        print("Second request:", response.status_code)
        sys.exit()

    with open(f"files/data{day}.txt", "w") as file:
        file.write(response.text)
