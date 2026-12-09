"""Reads a GitHub user's public contribution calendar and writes data/github.json."""
import json, re, sys, urllib.request, datetime
user = sys.argv[1]
year = datetime.date.today().year
days = {}
for y in (year - 1, year):
    url = f"https://github.com/users/{user}/contributions?from={y}-01-01&to={y}-12-31"
    html = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "streaks-sync"})).read().decode()
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        d = re.search(r'data-date="([\d-]+)"', tag); l = re.search(r'data-level="(\d)"', tag)
        if d and l and int(l.group(1)) > 0:
            days[d.group(1)] = int(l.group(1))
json.dump({"user": user, "updated": datetime.date.today().isoformat(), "days": dict(sorted(days.items()))}, open("data/github.json", "w"), indent=1)
print(len(days), "days with contributions")
