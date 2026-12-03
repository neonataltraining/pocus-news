"""Event calendar helpers.

collect: read the last 12 h of the event-submission topic on ntfy and add new
         suggestions to data/event-submissions.jsonl with status "pending".
         They are reviewed (checked against the organiser's website) before
         anything is added to events.json.
links:   same for the "Suggest a link" form on the Useful links page
         (data/link-suggestions.jsonl); reviewed before anything goes in links.json.
ics:     write events.ics (calendar feed people can subscribe to) from events.json.
"""
import json, os, re, sys, time, urllib.request, datetime

TOPIC = "https://ntfy.sh/pocus27-events-4638936259"
QUEUE = "data/event-submissions.jsonl"

def fetch(url):
    for i in range(3):
        try:
            return urllib.request.urlopen(url, timeout=30).read().decode()
        except OSError:
            if i == 2:
                raise
            time.sleep(30)

def load():
    if not os.path.exists(QUEUE):
        return []
    return [json.loads(l) for l in open(QUEUE, encoding="utf-8") if l.strip()]

def clean(v, n):
    return re.sub(r"\s+", " ", str(v or "")).strip()[:n]

def collect():
    seen = {s["id"] for s in load()}
    new = []
    for line in fetch(TOPIC + "/json?poll=1&since=12h").splitlines():
        m = json.loads(line)
        if m.get("event") != "message" or m["id"] in seen:
            continue
        msg = m.get("message", "")
        if not msg.startswith("EVENT "):
            continue
        try:
            d = json.loads(msg[6:])
        except ValueError:
            continue
        ev = {k: clean(d.get(k), n) for k, n in
              [("title", 160), ("start", 10), ("end", 10), ("city", 80), ("country", 80), ("type", 20),
               ("format", 20), ("topic", 20), ("organiser", 120), ("language", 10), ("url", 300), ("text", 500)]}
        new.append({"id": m["id"], "received": m["time"], "status": "pending", "event": ev})
    with open(QUEUE, "a", encoding="utf-8") as f:
        for s in new:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    print(len(new), "new event suggestions")

LINKTOPIC = "https://ntfy.sh/pocus27-links-7c41e9a2d5"
LINKQUEUE = "data/link-suggestions.jsonl"

def links():
    old = [json.loads(l) for l in open(LINKQUEUE, encoding="utf-8") if l.strip()] if os.path.exists(LINKQUEUE) else []
    seen = {s["id"] for s in old}
    new = []
    for line in fetch(LINKTOPIC + "/json?poll=1&since=12h").splitlines():
        m = json.loads(line)
        msg = m.get("message", "")
        if m.get("event") != "message" or m["id"] in seen or not msg.startswith("LINK "):
            continue
        try:
            d = json.loads(msg[5:].split("\n", 1)[0])
        except ValueError:
            continue
        ln = {k: clean(d.get(k), n) for k, n in [("name", 150), ("url", 300), ("why", 800), ("from", 100), ("email", 150)]}
        new.append({"id": m["id"], "received": m["time"], "status": "pending", "link": ln})
    with open(LINKQUEUE, "a", encoding="utf-8") as f:
        for s in new:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    print(len(new), "new link suggestions")

def esc(t):
    return str(t or "").replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")

def fold(line):
    out, b = [], line.encode()
    while len(b) > 74:
        cut = 74
        while (b[cut] & 0xC0) == 0x80:
            cut -= 1
        out.append(b[:cut].decode()); b = b" " + b[cut:]
    out.append(b.decode())
    return "\r\n".join(out)

def ics():
    events = json.load(open("events.json", encoding="utf-8"))
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Neonatal Training//Event calendar//EN",
         "CALSCALE:GREGORIAN", "X-WR-CALNAME:Neonatal & POCUS events", "REFRESH-INTERVAL;VALUE=DURATION:P1D"]
    for e in events:
        s = datetime.date.fromisoformat(e["start"])
        end = datetime.date.fromisoformat(e.get("end") or e["start"]) + datetime.timedelta(days=1)
        uid = s.strftime("%Y%m%d") + "-" + re.sub(r"[^A-Za-z0-9]", "", e["title"])[:40] + "@neonataltraining.org"
        place = ", ".join(x for x in [e.get("city"), e.get("country")] if x) or e.get("format", "")
        L += ["BEGIN:VEVENT", "UID:" + uid, "DTSTAMP:" + stamp, "DTSTART;VALUE=DATE:" + s.strftime("%Y%m%d"),
              "DTEND;VALUE=DATE:" + end.strftime("%Y%m%d"), "SUMMARY:" + esc(e["title"]),
              "LOCATION:" + esc(place), "URL:" + e.get("url", ""), "DESCRIPTION:" + esc(e.get("url", "")), "END:VEVENT"]
    L.append("END:VCALENDAR")
    open("events.ics", "w", encoding="utf-8", newline="").write("\r\n".join(fold(l) for l in L) + "\r\n")
    print(len(events), "events written to events.ics")

if __name__ == "__main__":
    {"collect": collect, "links": links, "ics": ics}[sys.argv[1]]()
