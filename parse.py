import json, datetime

from pathlib import Path


HAR_FILE = Path(__file__).parent / "raw" / "2026-08-02" / "stats.womensprobaseballleague.com.har"
PARSE_DIR = Path(__file__).parent / "parsed"

with open(HAR_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

print("HAR file:", HAR_FILE)
print("Entries:", len(data["log"]["entries"]))


def entry_data(entry):
    req = entry["request"]
    res = entry["response"]

    req_path_header = None

    for header in req.get("headers", []):
        if header["name"] == ":path":
            req_path_header = header["value"].split("?")[0]
            break

    url = req["url"]
    host = "/".join(url.split("/", 3)[:3]) if url.startswith("https://") else url
    identifier = url.split("/")[-1]

    res_text = res.get("content", {}).get("text", "")
    content_type = res.get("content", {}).get("mimeType", "UNK")

    date_str = None

    for header in res.get("headers", []):
        if header["name"] == "date":
            date_str = header["value"]
            break

    
    date = datetime.datetime.strptime(date_str, "%a, %d %b %Y %H:%M:%S %Z") if date_str else None

    return {
        "request": {
            "path": req_path_header,
            "host": host,
            "url": url,
            "identifier": identifier,
            "method": req["method"],
        },
        "response": {
            "status": res.get("status", None),
            "status_text": res.get("statusText", None),
            "content_type": content_type,
            "text": res_text,
            "json": json.loads(res_text) if content_type == "application/json" else {}
        },
        "ts": date
    }

valid_entries = []
for e in data["log"]["entries"]:
    entry = entry_data(e)

    if entry["ts"] is None:
        continue
    if entry["response"]["content_type"] != "application/json":
        print("\tSkipping non-JSON response: ", entry["request"]["method"], entry["request"]["url"])
        continue
    if "stats.womensprobaseballleague.com" not in entry["request"]["host"]:
        print("\tSkipping non-WPBL request: ", entry["request"]["method"], entry["request"]["url"])
        continue

    valid_entries.append(entry)

print("Writing new parsed responses...")

for e in sorted(valid_entries, key=lambda entry: entry["ts"]):
    ts = e["ts"]
    req = e["request"]
    res = e["response"]

    res_dir = PARSE_DIR / f"{ts.year:02}-{ts.month:02}-{ts.day:02}" / req["path"].strip("/") / req["method"] / str(res["status"])
    res_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{ts.hour:02}{ts.minute:02}{ts.second:02}.json"

    res_path = res_dir / filename

    print("\tWriting:", res_path)

    with open(res_path, "w") as f:
        json.dump(e["response"]["json"], f, indent=2)

print("Done.")
