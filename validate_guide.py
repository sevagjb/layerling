# Anchors are covered by the repository's guide tests (matched per section), so they are not checked here.
import re,sys,os,collections
REPO=sys.argv[1]; EN=REPO+"/docs/guide/en"; AR=REPO+"/docs/guide/ar"
pats={'ui':r'\{\{ui:[^}]+\}\}','value':r'\{\{value:[^}]+\}\}','shortcuts':r'\{\{shortcuts\}\}',
 'shot':r'\(shot:[^)]+\)','chapter':r'\(chapter:[^)]+\)','url':r'https?://[^\s)\]`،]+',
 'key':r'\[\[[^\]]+\]\]','h2':r'(?m)^## ','h3':r'(?m)^### ','li':r'(?m)^- ','ol':r'(?m)^\d+\. ','row':r'(?m)^\|','quote':r'(?m)^> '}
bad=0
for f in sorted(os.listdir(EN)):
    e=open(f"{EN}/{f}").read(); p=f"{AR}/{f}"
    if not os.path.exists(p): print("MISSING",f); bad+=1; continue
    a=open(p).read()
    for n,r in pats.items():
        ce,ca=collections.Counter(re.findall(r,e)),collections.Counter(re.findall(r,a))
        if ce!=ca:
            bad+=1; print(f,n,"EN-only:",dict(ce-ca),"AR-only:",dict(ca-ce))
    if not a.startswith('---\ntitle: '): bad+=1; print(f,"frontmatter")
print("problems:",bad)
