"""Build the brand guide PDF (and the Illustrator swap list) with headless Chrome.

Usage (from the repo root):
    python tools/build_pdf.py            # brand guide -> LTJBSA_Brand_Guidelines.pdf
    python tools/build_pdf.py --swaps    # also rebuild docs/LTJBSA_Illustrator_Color_Swaps.pdf

Needs Python 3 and Google Chrome (or Chromium / Microsoft Edge). Set CHROME to a
browser path if it isn't found automatically.
"""
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CANDIDATES = [
    os.environ.get("CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser", "msedge",
]


def chrome():
    for c in CANDIDATES:
        if not c:
            continue
        p = c if os.path.isfile(c) else shutil.which(c)
        if p:
            return p
    sys.exit("Chrome not found. Set the CHROME environment variable to your browser's path.")


def print_pdf(html, pdf):
    subprocess.run([chrome(), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()], check=True)
    print("wrote", pdf)


if __name__ == "__main__":
    subprocess.run([sys.executable, str(ROOT / "src" / "build_guide.py")], check=True)
    print_pdf(ROOT / "src" / "build" / "index.html", ROOT / "LTJBSA_Brand_Guidelines.pdf")
    if "--swaps" in sys.argv:
        print_pdf(ROOT / "docs" / "swap-list-src" / "index.html",
                  ROOT / "docs" / "LTJBSA_Illustrator_Color_Swaps.pdf")
