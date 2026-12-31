(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function toast(t){var d=document.createElement('div');d.className='toast';d.setAttribute('role','status');d.textContent=t;document.body.appendChild(d);setTimeout(function(){d.remove()},2600)}
// menu
var m=$('.menu'),n=$('#nav');if(m&&n)m.addEventListener('click',function(){var o=n.classList.toggle('open');m.setAttribute('aria-expanded',o)});
// count-up stats
$$('[data-count]').forEach(function(el){if(reduce)return;var to=+el.dataset.count,t0=null;el.textContent='0';
 var io=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;io.disconnect();
  function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1100),e=1-Math.pow(1-p,3);el.textContent=Math.round(to*e);if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)});io.observe(el)});
// reveal
if(!reduce&&'IntersectionObserver' in window){$$('.case,.flag,.ccard,.stat,.know>div').forEach(function(el){el.classList.add('reveal')});
 var ro=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');ro.unobserve(e.target)}})},{rootMargin:'0px 0px -40px 0px'});$$('.reveal').forEach(function(el){ro.observe(el)})}
// dashboard filters
var list=$('#cases');if(list){var q=$('#q'),sort=$('#sort'),pot='all',cnt=$('#count');
 function apply(){var t=(q.value||'').toLowerCase().trim(),k=0;$$('.case',list).forEach(function(c){var ok=(pot==='all'||c.dataset.pot===pot)&&(!t||c.dataset.text.indexOf(t)>-1);c.hidden=!ok;if(ok)k++});cnt.textContent='Showing '+k+' of '+$$('.case',list).length+' cases'}
 q.addEventListener('input',apply);
 $$('.chip').forEach(function(b){b.addEventListener('click',function(){pot=b.dataset.pot;$$('.chip').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});apply()})});
 var orig=$$('.case',list);sort.addEventListener('change',function(){var a=orig.slice();if(sort.value==='dollars')a.sort(function(x,y){return y.dataset.dollars-x.dataset.dollars});a.forEach(function(c){list.appendChild(c)})});apply()}
// office filter
var oq=$('#oq');if(oq)oq.addEventListener('input',function(){var t=oq.value.toLowerCase().trim();$$('.ocard').forEach(function(c){c.hidden=t&&c.dataset.text.indexOf(t)<0})});
// money map
$$('.mmap').forEach(function(svg){var sec=svg.closest('section');var data=JSON.parse(sec.querySelector('.mapdata').textContent);var box=sec.querySelector('.mapinfo');
 var GO={show:'What the records show',flags:'Red flags',records:'Records that would settle it',votes:'The votes',timeline:'Timeline'};
 function esc(t){var d=document.createElement('div');d.textContent=String(t==null?'':t);return d.innerHTML.replace(/"/g,'&quot;')}
 function safe(u){return /^https:\/\//.test(u)?u:'#'}
 function pick(el){$$('.sel',svg).forEach(function(x){x.classList.remove('sel')});el.classList.add('sel');var d=data[+el.dataset.i];
  var h='<h3>'+esc(d.t)+'</h3><p>'+(d.amt?'<span class="amt">'+esc(d.amt)+'</span>':'')+'<span class="st">'+esc(d.st)+'</span>'+esc(d.sd)+'</p><p>'+esc(d.note)+'</p>';
  if(d.src.length)h+='<p>'+d.src.map(function(s){return '<a class="src" href="'+esc(safe(s[1]))+'" target="_blank" rel="noopener noreferrer">'+esc(s[0])+'</a>'}).join(' ')+'</p>';
  if(GO[d.go])h+='<p><a href="#'+d.go+'">Go to: '+GO[d.go]+'</a></p>';box.innerHTML=h}
 $$('.node,.edge',svg).forEach(function(el){el.addEventListener('click',function(){pick(el)});el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(el)}})});
});
// copy letter
$$('.copy').forEach(function(b){b.addEventListener('click',function(){var t=document.getElementById(b.dataset.target).textContent;
 (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){toast('Letter copied. Paste it into your email.')},function(){var r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.target));var s=getSelection();s.removeAllRanges();s.addRange(r);toast('Letter selected. Press copy.')})})});
// "I sent it": dates and reminders for a records request. Nothing leaves the phone unless the person presses send in their own email.
(function(){var hosts=$$('.sentit');if(!hosts.length)return;
 // County holidays. 2026 from Executive Order 45-2025. 2027 is provisional until the county posts its order.
 var HOL='2026-12-25 2027-01-01 2027-01-18 2027-02-15 2027-05-31 2027-06-18 2027-07-05 2027-09-06 2027-10-11 2027-11-11 2027-11-25 2027-11-26 2027-12-24'.split(' ');
 function p2(n){return (n<10?'0':'')+n}
 function iso(d){return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())}
 function parse(s){var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');if(!a)return null;var d=new Date(+a[1],a[2]-1,+a[3],12);return iso(d)===s?d:null}
 function plus(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n,12)}
 function work(d,n){while(n>0){d=plus(d,1);var w=d.getDay();if(w!==0&&w!==6&&HOL.indexOf(iso(d))<0)n--}return d}
 function nice(d){return d.toLocaleDateString('en-US',{weekday:'short',month:'long',day:'numeric',year:'numeric'})}
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e}
 function link(c,x,h){var a=el('a',c,x);a.href=h;return a}
 function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
 function put(k,v){try{v?localStorage.setItem(k,v):localStorage.removeItem(k)}catch(e){}}
 function mail(to,s,b){return 'mailto:'+to+'?subject='+encodeURIComponent(s)+'&body='+encodeURIComponent(b.replace(/\r?\n/g,'\r\n'))}
 function icsText(s){return s.replace(/\\/g,'\\\\').replace(/;/g,'\\;').replace(/,/g,'\\,').replace(/\n/g,'\\n')}
 function fold(l){var o='',n=0;Array.from(l).forEach(function(ch){var b=unescape(encodeURIComponent(ch)).length;if(n+b>73){o+='\r\n ';n=1}o+=ch;n+=b});return o}
 hosts.forEach(function(h,i){var c=h.dataset.case,off=h.dataset.office,to=h.dataset.to,key='mw-sent:'+location.pathname+':'+i,page=location.origin+location.pathname;
  function steps(d){return [
   {d:work(d,10),t:'Day 10: did they write back?',n:'If the records will take more than 10 working days, the office has to tell you in writing.'},
   {d:plus(d,30),t:'Day 30: the answer is due',n:'Nothing by the end of the day? Come back to the page and send the follow-up.'},
   {d:plus(d,45),t:'Day 45: get free help',n:"Still nothing? Email Maryland's Public Access Ombudsman: pia.ombuds@oag.maryland.gov. It is free."}]}
  function ics(d){var now=new Date().toISOString().replace(/[-:]|\.\d+/g,''),L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Maryland Watch//I sent it//EN','CALSCALE:GREGORIAN','METHOD:PUBLISH'];
   steps(d).forEach(function(s,n){var day=iso(s.d).replace(/-/g,'');L.push('BEGIN:VEVENT','UID:'+iso(d)+'-'+n+'-'+Date.now()+'@marylandwatch.org','DTSTAMP:'+now,'DTSTART:'+day+'T090000','DTEND:'+day+'T091500','SUMMARY:'+icsText(s.t+' (records request)'),
    'DESCRIPTION:'+icsText(c+'\nSent to: '+off+' on '+nice(d)+'\n'+s.n+'\n'+page),'BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:'+icsText(s.t),'TRIGGER:PT0S','END:VALARM','END:VEVENT')});
   L.push('END:VCALENDAR');return L.map(fold).join('\r\n')+'\r\n'}
  function start(focus){h.textContent='';var b=el('button','btn btn-gold','I sent it');b.type='button';h.appendChild(b);h.appendChild(el('p','small','Tap after you press send. You get your deadline and reminders.'));b.addEventListener('click',function(){ask()});if(focus)b.focus()}
  function ask(){h.textContent='';var l=el('label','','What day did you send it?'),inp=el('input');inp.type='date';inp.value=iso(new Date());inp.max=iso(new Date());l.appendChild(inp);h.appendChild(l);
   var er=el('p','small');er.setAttribute('role','alert');var b=el('button','btn btn-dark','Show my dates');b.type='button';h.appendChild(b);h.appendChild(er);
   b.addEventListener('click',function(){var d=parse(inp.value);if(!d||iso(d)>iso(new Date())){er.textContent='Pick the day you sent it. It cannot be in the future.';return}put(key,iso(d));done(d,true)});inp.focus()}
  function done(d,focus){h.textContent='';var t=el('h5','','You sent it on '+nice(d)+'. Now they are on the clock.');t.tabIndex=-1;h.appendChild(t);
   var ol=el('ol');steps(d).forEach(function(s){var li=el('li');li.appendChild(el('b','',s.t));li.appendChild(el('br'));li.appendChild(document.createTextNode(nice(s.d)+'. '+s.n+' '));
    var day=iso(s.d).replace(/-/g,'');var g=link('','Add to Google Calendar','https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(s.t+' (records request)')+'&dates='+day+'T090000/'+day+'T091500&ctz=America/New_York&details='+encodeURIComponent(c+'\nSent to: '+off+' on '+nice(d)+'\n'+s.n+'\n'+page));g.target='_blank';g.rel='noopener noreferrer';li.appendChild(g);ol.appendChild(li)});h.appendChild(ol);
   var row=el('div','lbtns');
   if(iso(new Date())>iso(plus(d,30)))row.appendChild(link('btn btn-gold','Email the follow-up',mail(to,'Follow-up: Maryland Public Information Act request sent '+nice(d),'Dear Custodian of Records,\n\nOn '+nice(d)+' I sent a Maryland Public Information Act request about: '+c+'.\n\nGeneral Provisions Article Section 4-203 requires a decision within 30 days of receiving a request. I have not received one. Please send the records, or a written denial that gives the reason and the law you are relying on.\n\nThank you,\n[Your name]')));
   var dl=el('button','btn btn-dark','Add all 3 reminders');dl.type='button';row.appendChild(dl);
   dl.addEventListener('click',function(){var u=URL.createObjectURL(new Blob([ics(d)],{type:'text/calendar;charset=utf-8'})),a=link('','',u);a.download='records-request-reminders.ics';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},60000);toast('Open the file to add your reminders.')});
   row.appendChild(link('btn btn-ghost-dark','Tell Maryland Watch',mail('MarylandWatch@proton.me','I sent a records request: '+c,'I sent a records request.\n\nCase: '+c+'\nSent to: '+off+'\nDate sent: '+nice(d)+'\nPage: '+page+'\n\nI will let you know what they say.')));h.appendChild(row);
   h.appendChild(el('p','small','Inside Instagram, TikTok or Facebook? Open this page in Safari or Chrome so the reminders work.'));
   h.appendChild(el('p','small','"Tell Maryland Watch" opens an email for you to send, so we will see your email address. Your date is saved only on this device. Working days skip weekends and county holidays. The clock starts when the office receives your request.'));
   var u=el('button','undo','Change the date');u.type='button';u.addEventListener('click',ask);h.appendChild(u);if(focus)t.focus()}
  var d=parse(get(key));d?done(d):start()})})();
// share
$$('.share').forEach(function(b){b.addEventListener('click',function(){var d={title:b.dataset.title+' | Maryland Watch',url:location.href};
 if(navigator.share)navigator.share(d).catch(function(){});else if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){toast('Link copied.')})})});
// accordion sections + jump bar
(function(){
 var groups=[];
 function make(wrap,h2,nodes){if(!h2||!nodes.length)return;var id='acc'+groups.length;
  var b=document.createElement('button');b.className='acch';b.type='button';b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls',id);
  var t=document.createElement('span');t.textContent=h2.textContent;var c=document.createElement('span');c.className='chev';c.setAttribute('aria-hidden','true');
  b.appendChild(t);b.appendChild(c);h2.textContent='';h2.appendChild(b);h2.classList.add('acct');
  var body=document.createElement('div');body.className='accbody';body.id=id;var inn=document.createElement('div');inn.className='accin';body.appendChild(inn);
  h2.parentNode.insertBefore(body,h2.nextSibling);nodes.forEach(function(n){inn.appendChild(n)});body.inert=true;
  wrap.classList.add('acc');var g={wrap:wrap,btn:b,body:body,title:t.textContent};groups.push(g);b.addEventListener('click',function(){g.wrap.classList.contains('open')?shut(g,true):open(g,true)})}
 function kids(el){return Array.prototype.slice.call(el.childNodes)}
 $$('.casebody > section').forEach(function(sec){var h=sec.querySelector(':scope > h2');if(h)make(sec,h,kids(sec).filter(function(n){return n!==h}))});
 $$('.prose').forEach(function(pr){var hs=$$(':scope > h2',pr);if(hs.length<3)return;hs.forEach(function(h){var ns=[],n=h.nextSibling;while(n&&!(n.nodeType===1&&n.tagName==='H2')){ns.push(n);n=n.nextSibling}
   var w=document.createElement('div');pr.insertBefore(w,h);w.appendChild(h);ns.forEach(function(x){w.appendChild(x)});make(w,h,ns)})});
 var cand=$$('main > .wrap').filter(function(w){var h=w.querySelector(':scope > h2');return h&&!w.querySelector('#cases,.tabs,.ccard')});
 if(cand.length>=3)cand.forEach(function(w){var h=w.querySelector(':scope > h2');make(w,h,kids(w).filter(function(n){return n!==h}))});
 if(!groups.length)return;
 document.body.classList.add('hasacc');if($('.toc'))document.body.classList.add('hastoc');
 var lbHost=document.querySelector('[data-acc-open]'),L1=lbHost?lbHost.getAttribute('data-acc-open'):'Open all sections',L0=lbHost?lbHost.getAttribute('data-acc-close'):'Close all sections';
 var all=document.createElement('button');all.className='accall';all.type='button';all.textContent=L1;groups[0].wrap.parentNode.insertBefore(all,groups[0].wrap);
 var allOpen=false;all.addEventListener('click',function(){allOpen=!allOpen;groups.forEach(function(g){set(g,allOpen)});all.textContent=allOpen?L0:L1;all.classList.toggle('on',allOpen);upd()});
 function set(g,o){g.wrap.classList.toggle('open',o);g.btn.setAttribute('aria-expanded',o);g.body.inert=!o}
 function hh(){var t=$('header.top');return t?t.offsetHeight:0}
 function open(g,scroll){if(!allOpen)groups.forEach(function(x){if(x!==g&&x.wrap.classList.contains('open')){x.wrap.classList.add('snap');set(x,false);void x.body.offsetHeight;x.wrap.classList.remove('snap')}});
  set(g,true);if(scroll){var y=g.wrap.getBoundingClientRect().top+window.pageYOffset-hh()-10;window.scrollTo({top:y,behavior:reduce?'auto':'smooth'})}upd()}
 function shut(g,scroll){set(g,false);if(scroll){var r=g.wrap.getBoundingClientRect();if(r.top<hh()){window.scrollTo({top:r.top+window.pageYOffset-hh()-10,behavior:'auto'})}}upd()}
 function find(el){for(var i=0;i<groups.length;i++){if(groups[i].wrap===el||groups[i].wrap.contains(el))return groups[i]}return null}
 function go(hash,ev){if(!hash||hash.length<2)return;var el;try{el=document.getElementById(decodeURIComponent(hash.slice(1)))}catch(e){return}if(!el)return;var g=find(el);if(!g)return;
  if(ev)ev.preventDefault();var inside=el!==g.wrap&&g.body.contains(el);if(!g.wrap.classList.contains('open'))open(g,!inside);
  if(inside)setTimeout(function(){window.scrollTo({top:el.getBoundingClientRect().top+window.pageYOffset-hh()-60,behavior:reduce?'auto':'smooth'})},reduce?0:320);
  else if(g.wrap.classList.contains('open'))open(g,true);if(ev&&history.replaceState)history.replaceState(null,'',hash)}
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)go(a.getAttribute('href'),e)});
 if(location.hash)setTimeout(function(){go(location.hash)},60);
 // jump bar: hides while reading down, returns on scroll up
 var bar=document.createElement('div');bar.className='jumpbar';bar.setAttribute('role','region');bar.setAttribute('aria-label','Sections');
 var bAll=document.createElement('button');bAll.type='button';bAll.className='jb jb-all';bAll.textContent='All sections';
 var lab=document.createElement('span');lab.className='jl';
 var bNext=document.createElement('button');bNext.type='button';bNext.className='jb jb-next';
 bar.appendChild(bAll);bar.appendChild(lab);bar.appendChild(bNext);document.body.appendChild(bar);
 var cur=null;
 function upd(){cur=null;var top=hh();groups.forEach(function(g){if(g.wrap.classList.contains('open')){var r=g.wrap.getBoundingClientRect();if(r.top<top+4&&r.bottom>top+80)cur=g}});
  if(!cur){bar.classList.remove('on');return}lab.textContent=cur.title;var i=groups.indexOf(cur),nx=groups[i+1];bNext.hidden=!nx||allOpen;if(nx)bNext.textContent='Next: '+nx.title;
  bar.style.top=top+'px'}
 bAll.addEventListener('click',function(){allOpen=false;all.textContent=L1;all.classList.remove('on');groups.forEach(function(g){g.wrap.classList.add('snap');set(g,false);void g.body.offsetHeight;g.wrap.classList.remove('snap')});
  window.scrollTo({top:groups[0].wrap.getBoundingClientRect().top+window.pageYOffset-hh()-70,behavior:'auto'});bar.classList.remove('on');upd()});
 bNext.addEventListener('click',function(){var nx=groups[groups.indexOf(cur)+1];if(nx)open(nx,true);bar.classList.remove('on')});
 var ly=window.pageYOffset,acc=0,tick=false;
 window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;var y=window.pageYOffset,d=y-ly;ly=y;upd();if(!cur){acc=0;return}
   if(d>0){acc=0;bar.classList.remove('on')}else if(d<0){acc+=-d;if(acc>24)bar.classList.add('on')}})},{passive:true});
})();
// toc highlight
var links=$$('.toc a');if(links.length&&'IntersectionObserver' in window){var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('cur',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-30% 0px -60% 0px'});
 $$('.casebody section[id]').forEach(function(s){so.observe(s)})}
})();
