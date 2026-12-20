// node game/test/zufall.cjs – Spielcode und echte Physik, ohne Grafik und Audio.
const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const read = file => fs.readFileSync(__dirname + '/' + file, 'utf8');
const noop = () => {};
const stored = new Map();
const ctx = vm.createContext({
  Path2D: class {constructor(){return new Proxy({},{get:()=>noop})}}, console, performance, location: {search:'?test=1'}, document:{createElement:()=>({getContext:noop})},
  localStorage:{getItem:k=>stored.get(k),setItem:(k,v)=>stored.set(k,v),removeItem:k=>stored.delete(k)},
  innerWidth:1200, innerHeight:800, clearTimeout:noop, setTimeout:(f,n)=>{if(n<=450) f()}
});
ctx.window=ctx;
for (const [,script] of read('../blechschaden.html').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) {
  new vm.Script(script);
  vm.runInContext(script.replace(/\r/g,'').split('  (async () => {\n    try {\n      await Promise.race')[0]
    .replace('window.__bs = { Sim','window.__bs = { App, load, Sim') +
    (script.includes('window.__bs =')?'})();':''),ctx);
}
vm.runInContext(read('bot.js'),ctx);
const B=ctx.__bs;
B.load();
const A=Object.create(B.App.prototype);
let dialog;
const stub = new Proxy({}, {get:()=>noop});
Object.assign(A,{tries:{},scene:stub,sound:stub,applySet:noop,menu:noop,give:noop,checkAb:noop,
  game:{load:noop,_hud:noop,sim:{},pointers:new Set()},
  ui:new Proxy({gewonnen:o=>dialog=o,verloren:o=>dialog=o},{get:(obj,key)=>obj[key]||noop})});
B.S.d.zufall.seed=12345;
A.zufall();
const first=JSON.stringify(A.random.level);
A.restart();
assert.equal(JSON.stringify(A.random.level),first);
A.pause(); A.quit(); B.load(); A.zufall();
assert.equal(JSON.stringify(A.random.level),first);
A.game.phase='lost'; A.lost({left:1}); dialog.skip();
assert.equal(B.S.d.zufall.nr,1);
assert.notEqual(JSON.stringify(A.random.level),first);
function win() {
  A.game.phase='won';
  A.won({used:2,score:400,moths:2});
}
win(); A.restart(); win();
assert.equal(JSON.parse(stored.get('blechschaden.v1')).zufall.nr,2);
dialog.onNext();
assert.equal(A.random.nr,2);
assert.equal(Object.keys(B.S.d.lv).length,0);
A.quit(); A.startLevel(8,7);
A.story=(id,done)=>done();
win(); dialog.onNext();
assert.equal(A.random.nr,2);
A.quit(); A.startEndless();
assert.equal(A.endless.welle,1);
const layouts=new Set();
for(const n of [...Array.from({length:100},(_,i)=>i+1),1000000]) {
  const {level}=B.zufallsLevel(12345,n,'normal');
  const c=ctx.botLib.settleCheck(level);
  assert(c.alive===c.total && c.alive>0 && c.drift<0.2,'unstable '+n+' '+c.drift);
  layouts.add(JSON.stringify(level.m));
}
console.log('Transitions OK, unique layouts:',layouts.size);
assert(layouts.size>95);
for(const n of [1,10,67]) {
  const {level}=B.zufallsLevel(12345,n,'normal');
  const r=ctx.botLib.solve(level);
  assert(r.solved, "Bot failed at "+n);
  console.log(n, r.solved, r.shots);
}
