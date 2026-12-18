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
