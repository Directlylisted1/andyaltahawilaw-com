import re, io

src = io.open(r"C:\andyaltahawilaw.com\altahawi-law\inc\seo-keywords.php", encoding="utf-8").read()
kws = re.findall(r"'((?:[^'\\]|\\.)*)'", src)
kws = [k.replace("\\'", "'") for k in kws if len(k) > 2 and not k.startswith("aa_")]
seen = []
for k in kws:
    if k not in seen:
        seen.append(k)
io.open(r"C:\andyaltahawilaw.com\render\tools\keywords.txt", "w", encoding="utf-8").write("\n".join(seen))
print(len(seen))
