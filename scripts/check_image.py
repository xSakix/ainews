"""Check a daily JPEG and optionally register it for all Hugo languages."""
import argparse
import datetime
import pathlib
import tomllib

from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("date", type=datetime.date.fromisoformat)
parser.add_argument("--register", action="store_true")
args = parser.parse_args()
day = args.date
months = "january february march april may june july august september october november december".split()
slug = f"ai-daily-digest-for-{day.day}-{months[day.month - 1]}-{day.year}"
# Posts are filed in content/posts/YYYY/MM/.
src = pathlib.Path("content/posts")
if not any(any(src.rglob(slug + ext)) for ext in (".sk.md", ".md")):
    raise SystemExit("No matching digest")
url = f"images/digests/{day}.jpg"
photo = pathlib.Path("static") / url
if photo.stat().st_size > 1024 * 1024:
    raise SystemExit("Cover exceeds 1 MiB")
with Image.open(photo) as im:
    if im.format != "JPEG" or im.size != (1920, 1080) or im.mode != "RGB":
        raise SystemExit("Expected a 1920 x 1080 RGB JPEG")
    im.load()

config = pathlib.Path("hugo.toml")
raw = config.read_text(encoding="utf-8")
target = "/posts/**/" + slug
params = {"images": [url], "cover": {"image": url, "hiddenInList": True},
          "ShowToc": True, "TocOpen": True}
matches = [item for item in tomllib.loads(raw)["cascade"] if item["target"].get("path") == target]
if matches:
    if len(matches) != 1 or matches[0]["params"] != params:
        raise SystemExit("Conflicting digest settings")
elif args.register:
    # First matching cascade takes precedence. Keep the general TOC rule.
    rule = f'''[[cascade]]
  target = {{ path = "{target}" }}
  params = {{ ShowToc = true, TocOpen = true, images = ["{url}"], cover = {{ image = "{url}", hiddenInList = true }} }}

'''
    updated = raw.replace("[[cascade]]", rule + "[[cascade]]", 1)
    if tomllib.loads(updated)["cascade"][0] != {"target": {"path": target}, "params": params}:
        raise SystemExit("Could not register cover")
    config.write_text(updated, encoding="utf-8")
else:
    raise SystemExit("Missing cover rule. Use --register")
print(f"OK {photo} ({photo.stat().st_size} bytes)")
