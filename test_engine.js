const E=require('./engine'),assert=require('assert'),fs=require('fs');
function checkWave(s){let z=E.cp(s),fails=z.totalFails;for(let list of z.witness){for(let a of list)assert(E.action(z,a));E.settle(z);if(z.over||!z.requests.length)break}assert(!z.over&&z.requests.length===0&&z.totalFails===fails,JSON.stringify({seed:s.seed,day:s.day,hour:s.hour,requests:s.requests.map(r=>r.id),remaining:z.requests.map(r=>r.id)}))}
let initial=0,dynamic=0,wins=0,losses=0,other=[],bosses=new Set;
for(let n=0;n<100;n++){let s=E.newGame('QA'+n,'daily');assert.deepStrictEqual(s,E.newGame('QA'+n,'daily'));if(n%5)E.startDay(s,n%5);if(s.requests.length){checkWave(s);initial++}
 // Issue a fresh wave after legal random-ish actions; certify it separately.
 for(let j=0;j<2;j++){let k=s.board.findIndex(b=>b.cloud===1||b.cloud===2);if(k>=0)E.action(s,{kind:'squeeze',i:k});E.settle(s,true)}
 if(!s.over){s.requests=[];E.generate(s);if(s.requests.length){checkWave(s);dynamic++}}
 for(let i=0;i<36;i++){E.merge(s,i,3);assert(s.board[i].cloud<=3)}}
for(let n=0;n<8;n++){let s=E.newGame('WIN'+n,'daily'),key=-1,j=0;for(let g=0;g<90&&!s.over;g++){if(s.phase==='charms'){assert(E.chooseCharm(s,s.offer[0]));key=-1;continue}if(s.boss)bosses.add(s.boss.kind);let k=s.day*100+s.wave;if(k!==key){key=k;j=0}for(let a of s.witness?.[j++]||[])E.action(s,a);E.endTurn(s);assert(s.board.every(b=>b.cloud>=0&&b.cloud<=3))}if(s.won)wins++;else other.push([n,s.day,s.hour,s.over,s.wrath])}
for(let n=0;n<8;n++){let s=E.newGame('LOSE'+n);for(let g=0;g<90&&!s.over;g++){if(s.phase==='charms')E.chooseCharm(s,s.offer[0]);else E.endTurn(s)}if(s.over&&!s.won)losses++}
assert(initial===100&&wins>0&&losses>0);let report={seeds:100,certifiedInitial:initial,certifiedDynamic:dynamic,completeWins:wins,losses,bosses:[...bosses],other};console.log(report);fs.writeFileSync(__dirname+'/engine_results.json',JSON.stringify(report,null,2));
