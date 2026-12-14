#!/usr/bin/env python3
"""Build index.html: the template with the demo shader embedded (so the page works as one offline file)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
tpl = (root / "src" / "shadowl.template.html").read_text(encoding="utf-8")
demo = (root / "src" / "demo" / "09_vfd_vacuum_fluorescent_segments.glsl").read_text(encoding="utf-8")
marker = 'source:/*DEMO*/""'
assert tpl.count(marker) == 1, "demo marker missing in template"
out = tpl.replace(marker, "source:" + json.dumps(demo).replace("</", "<\\/"))
(root / "index.html").write_text(out, encoding="utf-8", newline="\n")
print("index.html", len(out), "bytes")
