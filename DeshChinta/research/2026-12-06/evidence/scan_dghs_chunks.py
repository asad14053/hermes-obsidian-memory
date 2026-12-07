from pathlib import Path
import re
base=Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/evidence')
for p in sorted(base.glob('dghs-chunk-*.js')):
    s=p.read_text(encoding='utf-8',errors='replace')
    found=[]
    for pat in [r'fetch\(',r'/api/',r'bulletin',r'measles',r'surveillance']:
        for m in re.finditer(pat,s,re.I):
            found.append((m.start(),pat,s[max(0,m.start()-250):m.start()+500]))
    if found:
        print('\nFILE',p.name,'HITS',len(found))
        for _,pat,ctx in found[:30]:
            print('PAT',pat,ctx.replace('\n',' ')[:800])
