"""Conservative check of the staged/tracked public surface. Never prints match contents."""
import pathlib, re, subprocess, sys
root=pathlib.Path(__file__).resolve().parents[1]
paths=subprocess.check_output(["git","-C",str(root),"ls-files","--cached","-z"]).decode().split("\0")
bad=[]
for item in filter(None,paths):
    p=pathlib.PurePosixPath(item)
    f=root/p
    if any(k in p.parts for k in ("private","data","References")) or (p.parts[0]=="Rst" and p.name!=".gitkeep") or p.name=="personal.local.tex" or f.suffix.lower() in {".pdf",".jpg",".jpeg",".png",".xlsx",".pptx"}:
        bad.append(item); continue
    if not f.is_file(): continue
    try: s=f.read_text(encoding="utf-8")
    except UnicodeError: bad.append(item); continue
    if re.search(r"(?<!\d)\d{10}(?!\d)",s) or re.search(r"(?<!\d)1[3-9]\d{9}(?!\d)",s):
        bad.append(item)
if bad:
    print("Review required:",len(bad),"file(s); inspect locally.")
    sys.exit(1)
print("Public file check passed.")
