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
// copy letter
$$('.copy').forEach(function(b){b.addEventListener('click',function(){var t=document.getElementById(b.dataset.target).textContent;
 (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){toast('Letter copied. Paste it into your email.')},function(){var r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.target));var s=getSelection();s.removeAllRanges();s.addRange(r);toast('Letter selected. Press copy.')})})});
// share
$$('.share').forEach(function(b){b.addEventListener('click',function(){var d={title:b.dataset.title+' | Maryland Watch',url:location.href};
 if(navigator.share)navigator.share(d).catch(function(){});else if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){toast('Link copied.')})})});
// toc highlight
var links=$$('.toc a');if(links.length&&'IntersectionObserver' in window){var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.toggle('cur',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-30% 0px -60% 0px'});
 $$('.casebody section[id]').forEach(function(s){so.observe(s)})}
})();
