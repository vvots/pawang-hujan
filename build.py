from pathlib import Path
p=Path(__file__).resolve().parent
s=(p/'shell.html').read_text()
for n in ['engine','lang','audio','ui']:s=s.replace('/*'+n.upper()+'*/',(p/(n+'.js')).read_text())
(p/'index.html').write_text(s)
(p/'Pawang_Hujan_Playable.html').write_text(s)
