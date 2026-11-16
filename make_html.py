import sys,re
src=open(sys.argv[1],encoding='utf-8').read()
fonts=open('fonts.css',encoding='utf-8').read()
def rep(old,new,count=1):
    global src
    assert src.count(old)>=1, old[:60]
    src=src.replace(old,new,count)
# fonts embedded instead of Google Fonts
src=re.sub(r'<link rel="preconnect"[^>]*>\s*<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>','<style>'+fonts+'</style>',src)
# speech via Android's own text-to-speech
rep("function fallbackSay(text){try{","function fallbackSay(text){if(window.AndroidTTS){try{AndroidTTS.speak(text)}catch(e){}return}try{")
# no cloud sync banner in the app
rep("function bannerHTML(){","function bannerHTML(){if(window.AndroidTTS)return '';")
rep("<li>Чтобы прогресс был общим на разных телефонах, владелец страницы приглашает остальных по почте с правом редактирования (кнопка «Поделиться»).</li>","<li>Прогресс хранится в этом телефоне. Если на одном телефоне учатся несколько человек, у каждого свой профиль.</li>")
# hardware back button
rep("render();\nif(!me)","window.appBack=function(){const m=$('#modalRoot');if(m.children.length&&me){m.innerHTML='';return true}if(!$('#sess').hidden){if(S&&S.done>0&&!S.timer&&!S.ended)finishSession(true);else closeSession();return true}if(ui.step!==null&&current()==='verbos'){ui.step=null;render();return true}if(ui.lesson&&current()==='gramatica'){ui.lesson=null;render();return true}if(current()!=='hoje'){location.hash='hoje';return true}return false};\nrender();\nif(!me)")
head='<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>'
open('app/assets/index.html','w',encoding='utf-8').write(head+src+'</body></html>')
print('ok',len(src)//1024,'KB')
