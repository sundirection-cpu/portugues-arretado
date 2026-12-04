# Português Arretado 1.2: режим «Экзамен» (Naturalização) — подготовка к курсу и собеседованию в Polícia Federal.
# Свои данные -> личные ответы по 10 темам, озвучка вопроса, проверка ответа голосом, фразы-переспросы, мини-экзамен.
# Запуск один раз: python3 patch_1_2_natur.py  (потом python3 make_web.py)
p = 'app/assets/index.html'
s = open(p, encoding='utf-8').read()
assert 'function viewNatur' not in s, 'уже применён'

# 1) значок и пункт меню, 7 колонок
s = s.replace("  check:'<svg", "  nat:'<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"4\" y=\"3\" width=\"16\" height=\"18\" rx=\"2\"/><path d=\"M8 8h8M8 12h8M8 16h5\"/></svg>',\n  check:'<svg", 1)
s = s.replace("['familia','Семья','fam']];", "['natur','Экзамен','nat'],['familia','Семья','fam']];", 1)
s = s.replace("nav .wrap{display:grid;grid-template-columns:repeat(6,1fr)", "nav .wrap{display:grid;grid-template-columns:repeat(7,1fr)", 1)
s = s.replace("familia:[viewFamilia,bindFamilia]};", "natur:[viewNatur,bindNatur],familia:[viewFamilia,bindFamilia]};", 1)

JS = r'''
/* ================= NATURALIZAÇÃO (1.2) ================= */
// Поля «о себе». Ответы собираются из них. Пишите по-португальски, подсказка — пример.
const NFIELDS=[
 ['sexo','Вы','sel',['m','f'],['Мужчина','Женщина']],
 ['nome','Полное имя','txt','Ivan Petrov'],
 ['idade','Возраст (числом)','txt','37'],
 ['cidade_natal','Родной город','txt','Minsk'],
 ['pais','Страна','txt','Bielorrússia'],
 ['nacionalidade','Национальность','txt','bielorrusso / bielorrussa'],
 ['chegada','Год приезда в Бразилию','txt','2023'],
 ['anos_br','Сколько лет в Бразилии (числом)','txt','3'],
 ['conjuge','Имя мужа или жены','txt','Ana'],
 ['filhos','Дети (по-португальски)','txt','um filho e uma filha'],
 ['filho_br','Кто родился в Бразилии','txt','minha filha Maria'],
 ['profissao','Профессия','txt','programador'],
 ['trabalho_onde','Где работаете','txt','em casa, pela internet'],
 ['empresa','Своя фирма?','txt','Sim, tenho um MEI.'],
 ['cidade','Город','txt','Recife'],
 ['bairro','Район','txt','Boa Viagem'],
 ['moradia','Жильё','txt','um apartamento'],
 ['comida','Любимая бразильская еда','txt','feijoada'],
 ['hobby','Хобби','txt','tocar violão'],
 ['viagens','Выезжали из Бразилии?','txt','Não, eu não saí do Brasil.']
];
const NG=f=>f.sexo==='f';
function nFill(tpl,f){
  return tpl.replace(/\{casado\}/g,NG(f)?'casada':'casado').replace(/\{conj_t\}/g,NG(f)?'Meu marido':'Minha esposa')
   .replace(/\{(\w+)\}/g,(m,k)=>{const v=(f[k]||'').trim();if(v)return v;const fd=NFIELDS.find(x=>x[0]===k);return '['+(fd?fd[1].toLowerCase():k)+']'});
}
// Темы: [вопрос pt, перевод вопроса, шаблон ответа]
const NTOPICS=[
 {t:'О себе',q:[
  ['Qual é o seu nome completo?','Как ваше полное имя?','Meu nome é {nome}.'],
  ['Quantos anos você tem?','Сколько вам лет?','Eu tenho {idade} anos.'],
  ['De onde você é?','Откуда вы?','Eu sou de {cidade_natal}, na {pais}.'],
  ['Qual é a sua nacionalidade?','Ваша национальность?','Eu sou {nacionalidade}.']]},
 {t:'Жизнь в Бразилии',q:[
  ['Quando você chegou ao Brasil?','Когда вы приехали в Бразилию?','Eu cheguei ao Brasil em {chegada}.'],
  ['Há quanto tempo você mora no Brasil?','Сколько вы живёте в Бразилии?','Eu moro no Brasil há {anos_br} anos.'],
  ['Por que você escolheu o Brasil?','Почему вы выбрали Бразилию?','Porque aqui é tranquilo, o clima é bom e as pessoas são acolhedoras. Minha família gosta muito daqui.'],
  ['Por que você quer se naturalizar?','Почему вы хотите натурализоваться?','Porque a minha vida é aqui. Minha família mora aqui e eu quero ter os mesmos direitos e deveres dos brasileiros.'],
  ['Você pretende ficar no Brasil?','Вы планируете остаться в Бразилии?','Sim, pretendo ficar para sempre. Nós compramos um apartamento aqui.']]},
 {t:'Семья',q:[
  ['Você é casado?','Вы женаты / замужем?','Sim, sou {casado}. {conj_t} se chama {conjuge}.'],
  ['Você tem filhos?','У вас есть дети?','Sim, tenho {filhos}.'],
  ['Algum filho nasceu no Brasil?','Кто-то из детей родился в Бразилии?','Sim, {filho_br} nasceu aqui no Brasil.'],
  ['Seus filhos estudam?','Ваши дети учатся?','Sim, meu filho estuda numa escola aqui perto de casa.']]},
 {t:'Работа',q:[
  ['Qual é a sua profissão?','Какая у вас профессия?','Eu sou {profissao}.'],
  ['Onde você trabalha?','Где вы работаете?','Eu trabalho {trabalho_onde}.'],
  ['Você tem empresa no Brasil?','У вас есть фирма в Бразилии?','{empresa}'],
  ['Como é o seu horário de trabalho?','Какой у вас график работы?','Eu trabalho de segunda a sexta, de manhã e à tarde.']]},
 {t:'Дом и район',q:[
  ['Onde você mora?','Где вы живёте?','Eu moro em {cidade}, no bairro {bairro}.'],
  ['Você mora em casa ou em apartamento?','Вы живёте в доме или в квартире?','Eu moro em {moradia}.'],
  ['O que tem perto da sua casa?','Что есть рядом с вашим домом?','Perto da minha casa tem um supermercado, uma farmácia e a praia.'],
  ['Como você vai ao supermercado?','Как вы добираетесь до магазина?','Eu vou de carro ou a pé, é perto.']]},
 {t:'Обычный день',q:[
  ['Como é o seu dia a dia?','Как проходит ваш обычный день?','Eu acordo cedo, levo meu filho para a escola, trabalho e à noite fico com a família.'],
  ['O que você faz no fim de semana?','Что вы делаете в выходные?','No fim de semana eu vou à praia com a família e descanso.'],
  ['Você gosta da comida brasileira?','Вам нравится бразильская еда?','Gosto muito. Minha comida preferida é {comida}.'],
  ['Qual é o seu hobby?','Какое у вас хобби?','Eu gosto de {hobby}.']]},
 {t:'Документы',q:[
  ['Você saiu do Brasil nos últimos anos?','Вы выезжали из Бразилии в последние годы?','{viagens}'],
  ['Você já teve problemas com a polícia ou com a justiça?','У вас были проблемы с полицией или судом?','Não, nunca tive nenhum problema.'],
  ['Você fala português no dia a dia?','Вы говорите по-португальски каждый день?','Sim, todos os dias: no mercado, no médico, com os vizinhos e na escola.'],
  ['Onde você aprendeu português?','Где вы учили португальский?','Eu aprendi aqui no Brasil, conversando com as pessoas e estudando em casa.']]},
 {t:'Магазин, врач, банк',q:[
  ['O que você está sentindo?','Что вас беспокоит? (у врача)','Estou com dor de cabeça e um pouco de febre.'],
  ['Vai pagar no débito, no crédito ou no Pix?','Как будете платить?','No Pix, por favor.'],
  ['Precisa de sacola?','Нужен пакет?','Não, obrigado, eu trouxe a minha.'],
  ['Em que posso ajudar?','Чем могу помочь?','Eu gostaria de abrir uma conta, por favor.']]},
 {t:'Вчера и завтра',q:[
  ['O que você fez ontem?','Что вы делали вчера?','Ontem eu trabalhei, fui ao mercado e jantei com a família.'],
  ['O que você vai fazer amanhã?','Что будете делать завтра?','Amanhã eu vou trabalhar e depois vou levar as crianças à praia.'],
  ['O que você fez no último fim de semana?','Что вы делали в прошлые выходные?','No último fim de semana eu fui à praia e visitei amigos.'],
  ['Quais são os seus planos para o futuro?','Какие у вас планы на будущее?','Eu quero continuar morando aqui, trabalhar e ver meus filhos crescerem no Brasil.']]}
];
const NREPEAT=[
 ['Pode repetir, por favor?','Повторите, пожалуйста'],
 ['Pode falar mais devagar, por favor?','Говорите медленнее, пожалуйста'],
 ['Desculpe, não entendi a pergunta.','Извините, я не понял вопрос'],
 ['O que significa essa palavra?','Что значит это слово?'],
 ['Um momento, por favor. Deixa eu pensar.','Минутку, дайте подумать'],
 ['Como se diz isso em português?','Как это сказать по-португальски?'],
 ['Eu entendo melhor quando a pessoa fala devagar.','Я лучше понимаю, когда говорят медленно'],
 ['Pode escrever para mim, por favor?','Можете написать мне?']
];
// Числа словами (0..2099) — для тренировки дат, возраста, адреса
const NUM1=['zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','dezesseis','dezessete','dezoito','dezenove'];
const NUM10=['','','vinte','trinta','quarenta','cinquenta','sessenta','setenta','oitenta','noventa'];
const NUM100=['','cento','duzentos','trezentos','quatrocentos','quinhentos','seiscentos','setecentos','oitocentos','novecentos'];
function numPt(n){
  if(n<20)return NUM1[n];
  if(n<100)return NUM10[Math.floor(n/10)]+(n%10?' e '+NUM1[n%10]:'');
  if(n===100)return 'cem';
  if(n<1000)return NUM100[Math.floor(n/100)]+(n%100?' e '+numPt(n%100):'');
  const m=Math.floor(n/1000),r=n%1000;
  return (m===1?'mil':numPt(m)+' mil')+(r?((r<100||r%100===0)?' e ':' ')+numPt(r):'');
}
const MESES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];
function nState(){if(!me.natur)me.natur={f:{},tp:{}};return me.natur}
function nAll(){const f=nState().f;const out=[];NTOPICS.forEach((T,ti)=>T.q.forEach((q,qi)=>out.push({ti,qi,q:q[0],ru:q[1],a:nFill(q[2],f)})));return out}
function nNumTask(){
  const kind=Math.floor(Math.random()*3);
  if(kind===0){const n=Math.floor(Math.random()*90)+10;const opts=shuffle([n,n+1>99?n-2:n+1,(n+10)%90+10,Math.floor(Math.random()*90)+10].filter((v,i,a)=>a.indexOf(v)===i)).slice(0,4);if(!opts.includes(n))opts[0]=n;return {type:'choice',prompt:'Какое число прозвучало?',speak:numPt(n),sayAfter:numPt(n),options:opts.map(String),answer:opts.indexOf(n),hint:'Нажмите на динамик, чтобы послушать'}}
  if(kind===1){const y=2015+Math.floor(Math.random()*12);const opts=shuffle([y,y+1,y-1,y+2]);return {type:'choice',prompt:'Какой год прозвучал?',speak:'em '+numPt(y),sayAfter:numPt(y),options:opts.map(String),answer:opts.indexOf(y),hint:'Год приезда и рождения детей спрашивают часто'}}
  const d=Math.floor(Math.random()*28)+1,m=Math.floor(Math.random()*12);const ph=(d===1?'primeiro':numPt(d))+' de '+MESES[m];
  const right=d+' '+MESES[m];const o=shuffle([right,(d%28+1)+' '+MESES[m],d+' '+MESES[(m+1)%12],(d%28+2)+' '+MESES[(m+11)%12]]);
  return {type:'choice',prompt:'Какая дата прозвучала?',speak:ph,sayAfter:ph,options:o,answer:o.indexOf(right)};
}
function nExamTasks(n){
  const all=nAll();const tp=nState().tp;
  const weight=x=>{const r=tp[x.ti+'.'+x.qi]||0;return Math.random()+ (r<0?1.2:r>2?-0.4:0.3)};
  const qs=all.map(x=>({x,w:weight(x)})).sort((a,b)=>b.w-a.w).slice(0,n-2).map(o=>o.x);
  const tasks=qs.map(x=>{const others=pick(all.filter(y=>y.a!==x.a&&!/\[/.test(y.a)),3).map(y=>y.a);const opts=shuffle([x.a,...others]);
    return {type:'choice',prompt:x.q,speak:x.q,sub:'Вопрос на собеседовании · '+x.ru,options:opts,answer:opts.indexOf(x.a),sayAfter:x.a,
      onResult:ok=>{const k=x.ti+'.'+x.qi;tp[k]=Math.max(-3,Math.min(5,(tp[k]||0)+(ok?1:-2)));save()}}});
  tasks.push(nNumTask(),nNumTask());
  return shuffle(tasks);
}
function nTopicTasks(ti){
  const f=nState().f;return NTOPICS[ti].q.map((q,qi)=>({type:'card',prompt:q[0],speak:q[0],sub:q[1],hint:'Ответьте вслух, потом откройте свой ответ',back:nFill(q[2],f),note:'Произнесите ответ ещё раз вслух'}));
}
ui.nTab=ui.nTab||'temas';ui.nTopic=ui.nTopic||0;
function viewNatur(){
  const st=nState(),f=st.f;
  const tabs=[['temas','Темы'],['dados','Мои данные'],['repetir','Переспросить']];
  const filled=NFIELDS.filter(x=>(f[x[0]]||'').trim()).length;
  let body='';
  if(ui.nTab==='dados'){
    body=`<p class="muted">Заполните один раз по-португальски. Из этого тренажёр соберёт ваши личные ответы для собеседования. Хранится только в этом телефоне.</p>
    <div class="stack" style="gap:10px">${NFIELDS.map(([k,l,t,ex,lab])=>t==='sel'?`<label class="stack" style="gap:4px"><span class="label">${esc(l)}</span><div class="row">${ex.map((v,i)=>`<button class="chip ${f[k]===v?'on':''}" data-nsex="${v}">${esc(lab[i])}</button>`).join('')}</div></label>`
      :`<label class="stack" style="gap:4px"><span class="label">${esc(l)}</span><input class="field" data-nf="${k}" value="${esc(f[k]||'')}" placeholder="${esc(ex)}" autocomplete="off" autocapitalize="off"></label>`).join('')}</div>
    <button class="btn primary" id="nSave">Сохранить</button>`;
  }else if(ui.nTab==='repetir'){
    body=`<p class="muted">Эти фразы спасают, когда не поняли вопрос. Выучите их первыми: так вы выигрываете время и не теряетесь.</p>
    <div class="wlist">${NREPEAT.map((p,i)=>`<div class="phr"><div style="min-width:0"><div class="pt">${esc(p[0])}</div><div class="ru">${esc(p[1])}</div></div><div class="btns">${speakBtn(p[0])}${dict?`<button class="icon-btn mic" data-nmic="r${i}" data-ntext="${esc(p[0])}" aria-label="Повторить вслух">${ICON.mic}</button>`:''}</div><div class="res" id="resnr${i}"></div></div>`).join('')}</div>`;
  }else{
    const T=NTOPICS[ui.nTopic];
    body=`${filled<8?`<div class="banner">Заполните «Мои данные» (сейчас ${filled} из ${NFIELDS.length}), и ответы станут вашими личными.</div>`:''}
    <div class="tabs">${NTOPICS.map((t,i)=>`<button class="chip ${ui.nTopic===i?'on':''}" data-nt="${i}">${esc(t.t)}</button>`).join('')}</div>
    <p class="muted small">${dict?'Послушайте вопрос, ответьте вслух и нажмите микрофон, чтобы проверить свой ответ.':'Послушайте вопрос и ответьте вслух. Проверка голосом работает в Safari и Chrome.'}</p>
    <div class="wlist">${T.q.map((q,i)=>{const a=nFill(q[2],f);return `<div class="phr" style="grid-template-columns:1fr auto"><div style="min-width:0"><div class="pt">${esc(q[0])}</div><div class="ru">${esc(q[1])}</div><div class="pt" style="margin-top:8px;color:var(--green)">${esc(a)}</div></div><div class="btns">${speakBtn(q[0])}${speakBtn(a)}${dict&&!/\[/.test(a)?`<button class="icon-btn mic" data-nmic="a${i}" data-ntext="${esc(a)}" aria-label="Сказать ответ">${ICON.mic}</button>`:''}</div><div class="res" id="resna${i}"></div></div>`}).join('')}</div>
    <div class="row"><button class="btn primary" id="nTrain">Тренировка темы</button><button class="btn blue" id="nExam">Мини-экзамен · 10 вопросов</button></div>`;
  }
  return `<div class="stack" style="gap:18px"><div class="stack" style="gap:6px"><h2>Экзамен на гражданство</h2><p class="muted">Вопросы, которые задают на курсе португальского и на собеседовании в Polícia Federal. Ваши ответы, озвучка и проверка голосом.</p></div>
  <div class="tabs">${tabs.map(([k,l])=>`<button class="chip ${ui.nTab===k?'on':''}" data-ntab="${k}">${l}</button>`).join('')}</div>${body}</div>`;
}
function bindNatur(){
  document.querySelectorAll('[data-ntab]').forEach(b=>b.onclick=()=>{ui.nTab=b.dataset.ntab;render()});
  document.querySelectorAll('[data-nt]').forEach(b=>b.onclick=()=>{ui.nTopic=+b.dataset.nt;render()});
  document.querySelectorAll('[data-nsex]').forEach(b=>b.onclick=()=>{nState().f.sexo=b.dataset.nsex;save();render()});
  if($('#nSave'))$('#nSave').onclick=()=>{const f=nState().f;document.querySelectorAll('[data-nf]').forEach(i=>f[i.dataset.nf]=i.value.trim());save();toast('Сохранено. Ответы обновлены.');ui.nTab='temas';render()};
  if($('#nTrain'))$('#nTrain').onclick=()=>runSession({title:NTOPICS[ui.nTopic].t,color:'var(--green)',tasks:nTopicTasks(ui.nTopic)});
  if($('#nExam'))$('#nExam').onclick=()=>runSession({title:'Мини-экзамен',color:'var(--blue)',tasks:nExamTasks(10),onDone:r=>{if(r.early)return;return r.bad?'Слабые вопросы будут чаще попадаться в следующий раз.':'Без ошибок! Так держать.'}});
  document.querySelectorAll('[data-nmic]').forEach(b=>b.onclick=()=>{
    if(dict.active()&&micTarget){dict.stop();return}
    const id=b.dataset.nmic;micTarget={i:'n'+id,text:b.dataset.ntext};micText='';
    const r=$('#resn'+id);if(r)r.innerHTML='<span class="muted">Говорите вслух…</span>';
    dict.start({language:'pt-BR'}).catch(e=>{micTarget=null;const r2=$('#resn'+id);if(r2)r2.innerHTML=`<span class="muted">${e&&e.code==='not_granted'?'Микрофон не разрешён.':'Микрофон сейчас недоступен.'}</span>`});
  });
}
'''
anchor = "const VIEWS={"
assert anchor in s
s = s.replace(anchor, JS + "\n" + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok 1.2 natur')
