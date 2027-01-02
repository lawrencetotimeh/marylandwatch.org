// PGCPS request pages. Picks one of five letter wordings per person, opens the email, and hands out a record at random so all of them get covered.
// Nothing is sent anywhere by this file. The choice is saved only on the person's own device.
(function(){
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function put(k,v){try{localStorage.setItem(k,v)}catch(e){}}
var dn=document.getElementById('reqdata');
if(dn){var d;try{d=JSON.parse(dn.textContent)}catch(e){d=null}
 if(d&&d.v&&d.v.length){var key='mw-var:'+d.id,i=parseInt(get(key),10);
  if(isNaN(i)||i<0||i>=d.v.length){i=Math.floor(Math.random()*d.v.length);put(key,String(i))}
  var L=d.v[i],href='mailto:'+d.to+'?subject='+encodeURIComponent(L.s)+'&body='+encodeURIComponent(L.b.replace(/\n/g,'\r\n'));
  var pre=document.getElementById('L-req');if(pre)pre.textContent='Subject: '+L.s+'\n\n'+L.b;
  var om=document.getElementById('openmail');if(om){om.href=href;if(om.dataset.auto)setTimeout(function(){location.href=href},600)}}}
var pick=document.getElementById('pickone');
if(pick)pick.addEventListener('click',function(){var items=[].slice.call(document.querySelectorAll('.reqitem'));if(!items.length)return;
 // every record can come up; the first group comes up twice as often
 var pool=[];items.forEach(function(x){pool.push(x);if(+x.dataset.tier===1)pool.push(x)});
 location.href=pool[Math.floor(Math.random()*pool.length)].dataset.href});
})();
