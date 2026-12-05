const src=require('fs').readFileSync('app.js','utf8');
const i=src.indexOf('  function wkey('), j=src.indexOf('  function testQ(');
eval(src.slice(i,j).replace(/function (\w+)/g,'global.$1=function'));
const T=[['ⓒ have','c → have',1],['ⓒ have','(c) have',1],['ⓔ said to','e: said to',1],['(B)-(C)-(A)-(D)','BCAD',1],['(B)-(C)-(A)-(D)','b, c, a, d',1],
['So, I use hand signals to calm him.','so i use hand signals to calm him',1],["She's an animal wrangler, and she uses hand signals to calm Max.","She is an animal wrangler and she uses hand signals to calm Max",1],
["I'm sorry","I am sorry",1],["Don't you think that's cool?","Do not you think that is cool",1],['zero-waste living','zero waste living',1],['is faster than','is fast than',0],
['ⓒ, ⓓ, ⓕ','c d f',1],['ⓒ, ⓓ, ⓕ','c, d',0],['remember','remembers',0],['We should keep an eye on them and their homes','we should keep an eye on them and their homes.',1],
['the order of scenes','the scenes order',0],["can't","cannot",1],['To stay healthy, I go to school after I exercise.','To stay healthy I go to school after I exercise',1]];
let bad=0;for(const [a,v,e] of T){const r=wsame(a,v)?1:0;if(r!==e){bad++;console.log('FAIL',a,'|',v,r)}}console.log('cases',T.length,'fail',bad);
