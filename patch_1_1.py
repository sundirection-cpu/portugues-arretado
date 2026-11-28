# 1.1: без Claude. Прогресс только в телефоне, микрофон через распознавание речи Android.
import re
p='app/assets/index.html'
s=open(p,encoding='utf-8').read()
a=s.index('function connectDb(){'); b=s.index('/* ================= PROGRESS')
s=s[:a]+r'''function connectDb(){
  dbState='off';
  if(window.AndroidMic&&!dict){dict=androidDict();setupDict()}
}
function androidDict(){
  let act=false;const fin=[],st=[];
  const emit=(l,v)=>l.forEach(f=>{try{f(v)}catch(e){}});
  return {
    active:()=>act,
    stop(){},
    onFinal(f){fin.push(f)},
    onState(f){st.push(f)},
    start(o){return new Promise((res,rej)=>{
      window.__micResult=(text,err)=>{act=false;
        if(err){rej({code:err});emit(st,{state:'idle'});return}
        res();if(text)emit(fin,{text});emit(st,{state:'idle'})};
      act=true;emit(st,{state:'listening'});
      try{AndroidMic.listen((o&&o.language)||'pt-BR')}catch(e){act=false;rej({code:'unavailable'})}
    })}
  };
}

'''+s[b:]
s=s.replace('Говорите… нажмите микрофон ещё раз, когда закончите.','Говорите фразу вслух…')
s=s.replace("save();if(dbRef)flush();","save();")
assert 'window.claude' not in s
open(p,'w',encoding='utf-8').write(s)
print('ok')
