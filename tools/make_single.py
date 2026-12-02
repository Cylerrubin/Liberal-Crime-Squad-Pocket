"""Pack the game in www/ into one HTML file with its art and sound built in.

Usage: python3 tools/make_single.py www LCS-Pocket.html
The result opens in any browser by double-clicking it and needs no other files.
"""
import base64
import json
import os
import sys


def main(src, out):
    html = open(os.path.join(src, "index.html"), encoding="utf-8").read()
    embedded = {}
    for folder, mime in (("assets", "image/png"), ("snd", "audio/mpeg")):
        for name in sorted(os.listdir(os.path.join(src, folder))):
            data = open(os.path.join(src, folder, name), "rb").read()
            embedded[folder + "/" + name] = "data:" + mime + ";base64," + base64.b64encode(data).decode()

    image_line = "i.src='assets/'+n+'.png';"
    script_start = "<script>\n/*CORE*/"
    for needle in (image_line, script_start):
        if html.count(needle) != 1:
            sys.exit("Could not find the expected line in index.html: " + needle)

    html = html.replace(image_line, "i.src=EMB['assets/'+n+'.png']||'assets/'+n+'.png';")
    html = html.replace(script_start, "<script>\nconst EMB=" + json.dumps(embedded) + ";\n</script>\n" + script_start)
    open(out, "w", encoding="utf-8").write(html)
    print("Wrote", out, os.path.getsize(out) // 1024, "KB with", len(embedded), "files built in")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
