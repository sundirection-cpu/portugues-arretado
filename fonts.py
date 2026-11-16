import re, base64, urllib.request
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'}
url='https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;900&family=Onest:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap'
css=urllib.request.urlopen(urllib.request.Request(url,headers=UA)).read().decode()
groups={}
for subset,b in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',css,re.S):
    if subset not in ('cyrillic','latin','latin-ext'): continue
    fam=re.search(r"font-family: '([^']+)'",b).group(1); w=int(re.search(r'font-weight: (\d+)',b).group(1))
    u=re.search(r'url\((https://[^)]+)\)',b).group(1); ur=re.search(r'unicode-range: ([^;]+);',b).group(1)
    g=groups.setdefault(u,{'fam':fam,'ur':ur,'w':[]}); g['w'].append(w)
out=[];total=0
for u,g in groups.items():
    data=urllib.request.urlopen(urllib.request.Request(u,headers=UA)).read();total+=len(data)
    out.append("@font-face{font-family:'%s';font-style:normal;font-weight:%d %d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"%(g['fam'],min(g['w']),max(g['w']),base64.b64encode(data).decode(),g['ur']))
open('fonts.css','w').write('\n'.join(out))
print(len(out),'files',total//1024,'KB')
