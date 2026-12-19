
from pathlib import Path
from html import escape
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
DOWNLOADS = ROOT / "downloads"
OUTPUT = ROOT / "index.html"


def format_size(size):
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(size)

    for unit in units:
        if value < 1024 or unit == "TB":
            return f"{value:.2f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024


def generate():
    if not DOWNLOADS.exists():
        raise FileNotFoundError("downloads folder does not exist")

    files = sorted(
        (p for p in DOWNLOADS.rglob("*") if p.is_file()),
        key=lambda p: str(p.relative_to(DOWNLOADS)).lower()
    )

    rows = []

    for file in files:
        relative = file.relative_to(DOWNLOADS)
        filename = relative.as_posix()
        url = "downloads/" + quote(filename, safe="/")
        display_name = escape(filename)
        size = format_size(file.stat().st_size)

        rows.append(
            f"""<tr>
<td><a href="{url}">{display_name}</a></td>
<td>{size}</td>
<td><a href="{url}">Download</a></td>
</tr>"""
        )

    if not rows:
        rows.append(
            '<tr><td colspan="3">No files available.</td></tr>'
        )

    html = """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"
"http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Download Center</title>
</head>
<body>

<h1>Download Center</h1>
<p>Welcome to the download center.</p>

<hr>

<h2>Available Files</h2>
<table border="1" cellpadding="8" cellspacing="0">
<tr>
<th>File Name</th>
<th>File Size</th>
<th>Link</th>
</tr>
""" + "\n".join(rows) + """
</table>

<hr>

<p>Total files: """ + str(len(files)) + """</p>
<p>Powered by GitHub Pages.</p>

</body>
</html>
"""

    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Generated {OUTPUT} ({len(files)} files)")


if __name__ == "__main__":
    generate()
