"""Ghép slides.html + theme.css thành deck.html, rồi in ra deck.pdf (1920x1080) bằng Chrome/Edge headless.

Chạy:  python build.py            -> deck.html + deck.pdf
       python build.py --no-pdf   -> chỉ deck.html (mở bằng trình duyệt để xem)
Footer và số trang được gắn tự động cho mọi slide, trừ slide có class "cover".
"""
import os, pathlib, re, shutil, subprocess, sys

# ---------- SỬA Ở ĐÂY ----------
TITLE = "Tên đề tài"
FOOT_LEFT = "Họ và tên · MSSV"                           # ô đỏ
FOOT_CENTER = "ĐẠI HỌC BÁCH KHOA HÀ NỘI · Tên đề tài"    # ô xám
# --------------------------------

ROOT = pathlib.Path(__file__).parent
# KaTeX chỉ nạp khi slide có công thức $$...$$ (dòng riêng) hoặc \(...\) (trong dòng); cần mạng lúc build
K = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/"
KATEX = (f'<link rel="stylesheet" href="{K}katex.min.css"><script defer src="{K}katex.min.js"></script>'
         f'<script defer src="{K}contrib/auto-render.min.js" onload="renderMathInElement(document.body,'
         r"{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\(',right:'\\)',display:false}]})" '"></script>')


def find_browser():
    cands = [os.environ.get("CHROME"), shutil.which("google-chrome"), shutil.which("chromium"),
             shutil.which("chromium-browser"), shutil.which("msedge"),
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in cands:
        if c and pathlib.Path(c).exists():
            return c
    sys.exit("Không tìm thấy Chrome/Edge. Đặt biến môi trường CHROME trỏ tới file chạy của trình duyệt.")


src = re.sub(r"<!--.*?-->", "", (ROOT / "slides.html").read_text(encoding="utf-8"), flags=re.S)
sections = re.findall(r"<section\b.*?</section>", src, flags=re.S)
assert sections, "slides.html không có <section> nào"
n = len(sections)
parts = []
for i, s in enumerate(sections, 1):
    if not re.match(r'<section[^>]*class="[^"]*\bcover\b', s):
        foot = (f'<div class="foot"><div class="f1"><p>{FOOT_LEFT}</p></div>'
                f'<div class="f2"><p>{FOOT_CENTER}</p></div><div class="f3"><p>{i} / {n}</p></div></div>')
        s = s[: s.rindex("</section>")] + foot + "</section>"
    parts.append(s)

html = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{TITLE}</title>
{KATEX if re.search(r"[$][$]|\\[(]", src) else ""}<style>{(ROOT / "theme.css").read_text(encoding="utf-8")}</style></head>
<body>{"".join(parts)}</body></html>"""
out_html = ROOT / "deck.html"
out_html.write_text(html, encoding="utf-8")
print(f"{n} slide -> {out_html}")

if "--no-pdf" not in sys.argv:
    out_pdf = ROOT / "deck.pdf"
    # virtual-time-budget: chờ nạp font và ảnh trước khi in
    subprocess.run([find_browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=15000", f"--print-to-pdf={out_pdf}", out_html.as_uri()], check=True)
    print(f"-> {out_pdf}")
