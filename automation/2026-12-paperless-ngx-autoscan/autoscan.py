#!/usr/bin/env python3
"""Watch an eSCL scanner; when paper is put into the feeder, scan it into Paperless."""
import io, os, re, time, shutil, urllib.request, urllib.error
import img2pdf
from PIL import Image

URLS = os.environ.get("SCANNER_URL", "http://192.0.2.50/eSCL").split(",")
BASE = URLS[0]
CONSUME = os.environ.get("CONSUME_DIR", "/opt/paperless/consume")
TMP = os.environ.get("TMP_DIR", os.environ.get("STATE_DIRECTORY", "/var/lib/autoscan"))
DELAY = int(os.environ.get("DELAY", "5"))       # seconds to straighten the stack
POLL = int(os.environ.get("POLL", "3"))
DPI = int(os.environ.get("DPI", "300"))         # stored resolution
BLANK = float(os.environ.get("BLANK", "0.0005"))  # share of dark pixels

JOB = """<?xml version="1.0" encoding="UTF-8"?>
<scan:ScanSettings xmlns:scan="http://schemas.hp.com/imaging/escl/2011/05/03" xmlns:pwg="http://www.pwg.org/schemas/2010/12/sm">
<pwg:Version>2.5</pwg:Version><scan:Intent>Document</scan:Intent>
<pwg:ScanRegions><pwg:ScanRegion><pwg:ContentRegionUnits>escl:ThreeHundredthsOfInches</pwg:ContentRegionUnits>
<pwg:XOffset>0</pwg:XOffset><pwg:YOffset>0</pwg:YOffset><pwg:Width>2480</pwg:Width><pwg:Height>3508</pwg:Height>
</pwg:ScanRegion></pwg:ScanRegions>
<pwg:InputSource>Feeder</pwg:InputSource><scan:Duplex>true</scan:Duplex>
<scan:ColorMode>RGB24</scan:ColorMode><scan:XResolution>300</scan:XResolution><scan:YResolution>300</scan:YResolution>
<pwg:DocumentFormat>image/jpeg</pwg:DocumentFormat></scan:ScanSettings>"""


def status():
    with urllib.request.urlopen(BASE + "/ScannerStatus", timeout=10) as r:
        xml = r.read().decode("utf-8", "replace")
    state = re.search(r"<pwg:State>(\w+)<", xml)
    adf = re.search(r"<scan:AdfState>(\w+)<", xml)
    return (state.group(1) if state else ""), (adf.group(1) if adf else "")


def is_blank(jpeg):
    img = Image.open(io.BytesIO(jpeg)).convert("L")
    w, h = img.size
    img = img.crop((w // 30, h // 30, w - w // 30, h - h // 30))  # ignore edge shadows
    return sum(img.histogram()[:160]) / (img.width * img.height) < BLANK


def shrink(jpeg):
    """The scanner offers no 150 dpi, so scan at 300 and scale down if DPI is lower."""
    if DPI >= 300:
        return jpeg  # keep the original scan, no recompression
    img = Image.open(io.BytesIO(jpeg))
    img = img.resize((img.width * DPI // 300, img.height * DPI // 300), Image.LANCZOS)
    out = io.BytesIO()
    img.save(out, "JPEG", quality=75, optimize=True, dpi=(DPI, DPI))
    return out.getvalue()


def scan():
    req = urllib.request.Request(BASE + "/ScanJobs", JOB.encode(), {"Content-Type": "text/xml"})
    with urllib.request.urlopen(req, timeout=30) as r:
        job = r.headers["Location"]
    job = BASE + "/ScanJobs/" + job.rstrip("/").split("/")[-1]  # printer may return its host name
    pages, busy = [], 0
    while True:
        try:
            with urllib.request.urlopen(job + "/NextDocument", timeout=120) as r:
                pages.append(r.read())
            busy = 0
            print(f"page {len(pages)} received", flush=True)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return pages
            if e.code != 503 or busy > 30:
                raise
            busy += 1
            time.sleep(2)


def save(pages):
    kept = [p for p in pages if not is_blank(p)] or pages
    name = os.environ.get("PREFIX", "scan") + time.strftime("_%Y-%m-%d_%H%M%S.pdf")
    tmp = os.path.join(TMP, name)
    with open(tmp, "wb") as f:
        f.write(img2pdf.convert([shrink(p) for p in kept]))
    shutil.move(tmp, os.path.join(CONSUME, name))
    print(f"{name}: {len(kept)} of {len(pages)} pages (blank pages dropped)", flush=True)


def main():
    global BASE
    armed = False  # only react to empty -> loaded, so a failed job is not repeated
    online = None
    while True:
        try:
            state, adf = status()
            if online is not True:
                print(f"scanner reachable, {state}, {adf}", flush=True)
                online = True
            if adf == "ScannerAdfEmpty":
                armed = True
            elif adf == "ScannerAdfLoaded" and armed and state == "Idle":
                time.sleep(DELAY)
                if status() == ("Idle", "ScannerAdfLoaded"):
                    armed = False
                    print("paper detected, scanning", flush=True)
                    pages = scan()
                    if pages:
                        save(pages)
        except Exception as e:
            if online is not False:
                print(f"error: {e!r}", flush=True)
                online = False
            BASE = URLS[(URLS.index(BASE) + 1) % len(URLS)]  # try the next address
        time.sleep(POLL)


if __name__ == "__main__":
    main()
