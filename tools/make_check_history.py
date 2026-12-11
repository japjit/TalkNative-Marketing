#!/usr/bin/env python3
"""Turns seed/check-entries.json into the CheckHistory.json the app reads (dates at today's times)."""
import datetime, json, sys, uuid, pathlib
seed = pathlib.Path(__file__).resolve().parent.parent / "seed"
ref = datetime.datetime(2001, 1, 1, tzinfo=datetime.timezone.utc)  # Foundation's reference date
today = datetime.date.today()
out = []
for e in json.loads((seed / "check-entries.json").read_text()):
    h, m = map(int, e.pop("time").split(":"))
    when = datetime.datetime(today.year, today.month, today.day, h, m).astimezone()
    out.append({"id": str(uuid.uuid4()).upper(), "timestamp": (when - ref).total_seconds(),
                "note": e.pop("note", None), **e})
(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else seed / "CheckHistory.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
