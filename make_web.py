# Веб-версия для iPhone (Safari -> «На экран Домой»): docs/ для GitHub Pages.
import os,re
from PIL import Image
p='app/assets/index.html'
s=open(p,encoding='utf-8').read()
# общий код: микрофон браузера, без баннера облака
if 'function webDict' not in s:
    s=s.replace("if(window.AndroidMic&&!dict){dict=androidDict();setupDict()}",
     "if(window.AndroidMic&&!dict){dict=androidDict();setupDict()}\n  else if((window.SpeechRecognition||window.webkitSpeechRecognition)&&!dict){dict=webDict();setupDict()}")
    s=s.replace("function androidDict(){",r'''function webDict(){
  const R=window.SpeechRecognition||window.webkitSpeechRecognition;let r=null,act=false;const fin=[],st=[];
  const emit=(l,v)=>l.forEach(f=>{try{f(v)}catch(e){}});
  return {
    active:()=>act,
    stop(){try{r&&r.stop()}catch(e){}},
    onFinal(f){fin.push(f)},
    onState(f){st.push(f)},
    start(o){return new Promise((res,rej)=>{
      try{r=new R();r.lang=(o&&o.language)||'pt-BR';r.interimResults=false;r.continuous=false;r.maxAlternatives=1;
        r.onresult=e=>{const t=e.results&&e.results[0]&&e.results[0][0]?e.results[0][0].transcript:'';if(t)emit(fin,{text:t})};
        r.onend=()=>{act=false;emit(st,{state:'idle'})};
        r.start();act=true;emit(st,{state:'listening'});res();
      }catch(e){act=false;rej({code:'unavailable'})}
    })}
  };
}
function androidDict(){''',1)
s=s.replace("function bannerHTML(){if(window.AndroidTTS)return '';","function bannerHTML(){return '';")
assert 'function webDict' in s and "bannerHTML(){return '';" in s
open(p,'w',encoding='utf-8').write(s)
# docs/
os.makedirs('docs',exist_ok=True)
head='<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="default"><meta name="apple-mobile-web-app-title" content="Arretado"><meta name="theme-color" content="#ffffff"><title>Português Arretado</title><link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">'
w=s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+head,1)
sw="<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js');if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();</script>"
w=w.replace('</body></html>',sw+'</body></html>')
open('docs/index.html','w',encoding='utf-8').write(w)
im=Image.open('icon-512.png').convert('RGBA')
for n in (180,192,512):
    bg=Image.new('RGB',im.size,(255,255,255));bg.paste(im,mask=im.split()[3])
    bg.resize((n,n),Image.LANCZOS).save(f'docs/icon-{n}.png')
open('docs/manifest.json','w').write('{"name":"Português Arretado","short_name":"Arretado","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#ffffff","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]}')
v='pa-'+str(abs(hash(w))%10**8)
open('docs/sw.js','w').write("const C='%s',F=['./','index.html','manifest.json','icon-180.png','icon-192.png','icon-512.png'];\nself.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F)))});\nself.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));\nself.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});\n"%v)
print('ok',len(w)//1024,'KB')
