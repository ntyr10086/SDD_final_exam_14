"""產生靜態網站：把 config.py 的清單放進 site/template.html，輸出到 _site/index.html。"""

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import ai_parser  # noqa: E402
import config  # noqa: E402

settings = {
    "categories": config.CATEGORIES,
    "urgencies": config.URGENCIES,
    "buildings": config.BUILDINGS,
    "statuses": config.STATUSES,
    "defaultUrgency": config.DEFAULT_URGENCY,
    "initialStatus": config.INITIAL_STATUS,
    "doneStatus": config.DONE_STATUS,
    "unknown": config.UNKNOWN,
    "all": config.ALL,
    "maxLength": config.MAX_DESCRIPTION_LENGTH,
    "keywords": ai_parser.FAKE_KEYWORDS,
    "version": os.environ.get("GITHUB_SHA", "local")[:7],
}

template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
output = ROOT / "_site" / "index.html"
output.parent.mkdir(exist_ok=True)
output.write_text(
    template.replace("__SETTINGS__", json.dumps(settings, ensure_ascii=False)),
    encoding="utf-8",
)
print(f"已產生 {output}")
