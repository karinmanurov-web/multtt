// Экспорт спрайтов героев/кота на прозрачном фоне: node tools/export_sprites.js  (сервер на :8765)
// Фон — хромакей #00ff00 в рендере, потом вырезается (Pillow, tools/key_sprites.py).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const POSES = ['idle','wave','point','present','hands_up','shrug','facepalm','think','arms_cross','hips','cheer','measure'];
const EMOS = ['neutral','happy','laugh','surprised','worried','smug','confused'];
const shots = [];
for (const who of ['eng','bld']) for (const p of POSES) shots.push({ who, pose: p, emo: p==='facepalm'?'worried':p==='cheer'?'happy':p==='think'?'confused':p==='shrug'?'neutral':p==='hands_up'?'surprised':'happy' });
for (const who of ['eng','bld']) for (const e of EMOS) shots.push({ who, pose: 'idle', emo: e, name: `${who}_face_${e}` });
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('http://localhost:8765/index.html?v=' + Date.now()); await p.waitForTimeout(800);
  await p.evaluate(async () => { const e = multtt.eng; e.setLibrary(await (await fetch('library.json')).json()); e.setQuality && e.setQuality(1); });
  for (const s of shots) {
    const scene = { id:'sprite', duration: 3, start: { location: 'chroma', chars: { [s.who]: { x: 540, face: 'right' } } },
      defs: { locations: { chroma: { groundY: 1250, layers: [{ p: 1, shapes: [{ t:'rect', x:0,y:0,w:1080,h:1920, fill:'#00ff00' }] }] } } },
      beats: [{ t: 0.05, do: 'pose', who: s.who, pose: s.pose }, { t: 0.05, do: 'emote', who: s.who, emotion: s.emo }] };
    const rep = await p.evaluate(sc => { const r = multtt.eng.load(sc); return r.errors; }, scene);
    if (rep.length) { console.log(s, rep); continue; }
    await p.evaluate(() => multtt.eng.render(1.2));
    const d = await p.evaluate(() => multtt.eng.ctx.canvas.toDataURL('image/png'));
    fs.writeFileSync(`site_kit/png/_raw_${s.name || s.who + '_' + s.pose}.png`, Buffer.from(d.split(',')[1], 'base64'));
  }
  for (const pr of ['cat17','cat_hat','cat_lie']) {
    const scene = { id:'sprite', duration: 3, start: { location: 'chroma', chars: {} },
      defs: { locations: { chroma: { groundY: 1250, layers: [{ p: 1, shapes: [{ t:'rect', x:0,y:0,w:1080,h:1920, fill:'#00ff00' }] }] } } },
      beats: [{ t: 0, do: 'spawn', id: 'c', prop: pr, x: 540, y: 1250, scale: 4, layer: 'front' }] };
    const rep = await p.evaluate(sc => multtt.eng.load(sc).errors, scene);
    if (rep.length) { console.log(pr, rep); continue; }
    await p.evaluate(() => multtt.eng.render(1.0));
    const d = await p.evaluate(() => multtt.eng.ctx.canvas.toDataURL('image/png'));
    fs.writeFileSync(`site_kit/png/_raw_${pr}.png`, Buffer.from(d.split(',')[1], 'base64'));
  }
  await b.close();
})();
