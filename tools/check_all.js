// Проверка всех сцен из manifest.json: ошибки/предупреждения/длительность. Запуск: node tools/check_all.js (сервер на :8765)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();
await p.goto('http://localhost:8765/index.html?v='+Date.now());await p.waitForTimeout(800);
const r=await p.evaluate(async()=>{const e=multtt.eng,lib=await (await fetch('library.json')).json();e.setLibrary(lib);const m=await (await fetch('manifest.json')).json();const out=[];const cache={};
for(const x of m.scenes){const lf=x.langs&&x.langs.ru;if(lf){cache[lf]=cache[lf]||await (await fetch(lf)).json();e.setTexts(cache[lf]);}const s=await (await fetch(x.file)).json();let rep;try{rep=e.load(s);}catch(er){out.push([x.id,'THROW',String(er)]);continue;}out.push([x.id,+rep.info.duration.toFixed(1),rep.errors.length,rep.warnings.length,rep.warnings.join('|').slice(0,100)]);}return out;});
console.log(JSON.stringify(r));await b.close();})();
