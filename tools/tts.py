#!/usr/bin/env python3
"""Озвучка закадрового текста сюжета.
Примеры:
  python tools/tts.py --sample                       # проба голосов на 3 фразах
  python tools/tts.py --story 17                     # весь сюжет, Silero (aidar)
  python tools/tts.py --story 17 --only s03          # только одна сцена
  python tools/tts.py --story 17 --engine edge --voice ru-RU-DmitryNeural
Результат (папка audio/story_17/):
  lines/n00.wav ...            — по файлу на фразу
  scenes/story_17_s01.wav ...  — дорожка сцены: фразы с теми же паузами, что в сценарии (старт 0.3 с, пауза после фразы = gap из сцены)
  timings.csv                  — сцена, ключ, старт, длительность, текст
"""
import argparse, asyncio, csv, glob, json, os, re, struct, subprocess, sys, wave
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SR = 48000

def normalize(t):
    t = t.replace('«', '').replace('»', '').replace('₽', ' рублей').replace('×', ' умножить на ')
    t = re.sub(r'\s+[—–-]\s+', ', ', t)
    return re.sub(r'\s+', ' ', t).strip()

# ───────── движки ─────────
class Silero:
    def __init__(s, voice):
        import torch
        s.torch = torch; s.voice = voice or 'aidar'
        torch.set_num_threads(4)
        s.model, _ = torch.hub.load('snakers4/silero-models', 'silero_tts', language='ru', speaker='v4_ru')
    def say(s, text, path, rate):
        a = s.model.apply_tts(text=text, speaker=s.voice, sample_rate=SR, put_accent=True, put_yo=True)
        write_wav(path, [int(max(-1, min(1, float(x))) * 32767) for x in a.tolist()])
        if rate != 1.0: retempo(path, rate)

class Edge:
    def __init__(s, voice): s.voice = voice or 'ru-RU-DmitryNeural'
    def say(s, text, path, rate):
        import edge_tts
        mp3 = path[:-4] + '.mp3'
        pct = f"{int(round((rate - 1) * 100)):+d}%"
        asyncio.run(edge_tts.Communicate(text, s.voice, rate=pct).save(mp3))
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-ar', str(SR), '-ac', '1', path]); os.remove(mp3)

class Dummy:   # проверка логики без озвучки: тон длиной по числу символов
    def __init__(s, voice): pass
    def say(s, text, path, rate):
        import math
        n = int(SR * len(text) / 14 / rate)
        write_wav(path, [int(3000 * math.sin(2 * math.pi * 220 * i / SR)) for i in range(n)])

def run(cmd): subprocess.run(cmd, check=True)
def retempo(path, rate):
    tmp = path + '.tmp.wav'; run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-filter:a', f'atempo={rate}', tmp]); os.replace(tmp, path)
def write_wav(path, samples):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(struct.pack('<%dh' % len(samples), *samples))
def read_wav(path):
    with wave.open(path, 'rb') as w:
        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2, path
        raw = w.readframes(w.getnframes())
    return list(struct.unpack('<%dh' % (len(raw) // 2), raw))

# ───────── сюжет ─────────
def scene_lines(story):
    """[(scene_id, [(key, gap)])] — реплики диктора в порядке следования"""
    out = []
    for f in sorted(glob.glob(f'{ROOT}/scenes/story_{story:02d}_s*.json')):
        sc = json.load(open(f, encoding='utf-8')); lines = []
        for b in sc['beats']:
            if b.get('do') == 'say' and b.get('who') == 'narr':
                lines.append((b['line'], b.get('gap', 0.25) if 'after' in b else None))
        out.append((sc['id'], lines))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--story', type=int); ap.add_argument('--engine', default='silero', choices=['silero', 'edge', 'dummy'])
    ap.add_argument('--voice'); ap.add_argument('--rate', type=float, default=1.0, help='скорость речи, 1.0 = как есть (0.9 медленнее)')
    ap.add_argument('--only', help='например s03 — только эта сцена'); ap.add_argument('--sample', action='store_true')
    a = ap.parse_args()
    if a.sample:
        phrases = ['Розетка. На дереве. Заказчица в полном восторге.', 'Чайник щёлкает. И свет гаснет. Не только у них. Во всём районе.', 'Кто виноват: инженер, строитель или чайник? Пишите в комментариях!']
        voices = [('silero', v) for v in ('aidar', 'eugene')] + [('edge', 'ru-RU-DmitryNeural')] if a.engine != 'dummy' else [('dummy', 'x')]
        for eng, v in voices:
            try:
                e = {'silero': Silero, 'edge': Edge, 'dummy': Dummy}[eng](v)
            except Exception as ex:
                print(f'пропуск {eng}/{v}: {ex}'); continue
            for i, t in enumerate(phrases):
                p = f'{ROOT}/audio/_sample/{eng}_{v}_{i+1}.wav'; os.makedirs(os.path.dirname(p), exist_ok=True); e.say(normalize(t), p, a.rate); print('готово', p)
        return
    if not a.story: ap.error('нужен --story N или --sample')
    e = {'silero': Silero, 'edge': Edge, 'dummy': Dummy}[a.engine](a.voice)
    lang = json.load(open(f'{ROOT}/lang/story_{a.story:02d}.ru.json', encoding='utf-8'))['lines']
    base = f'{ROOT}/audio/story_{a.story:02d}'; os.makedirs(base + '/scenes', exist_ok=True)
    rows = []; cache = {}
    for sid, lines in scene_lines(a.story):
        if a.only and not sid.endswith('_' + a.only): continue
        t = 0.3; track = [0] * int(SR * 0.3)
        for key, gap in lines:
            if key not in cache:
                p = f'{base}/lines/{key}.wav'; e.say(normalize(lang[key]), p, a.rate); cache[key] = read_wav(p)
            if gap is not None: track += [0] * int(SR * gap); t += gap
            rows.append([sid, key, round(t, 2), round(len(cache[key]) / SR, 2), lang[key]])
            track += cache[key]; t += len(cache[key]) / SR
        write_wav(f'{base}/scenes/{sid}.wav', track); print(f'{sid}: {t:.1f} с')
    with open(base + '/timings.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([['сцена', 'ключ', 'старт, с', 'длительность, с', 'текст']] + rows)
    print('готово →', base)
main()
