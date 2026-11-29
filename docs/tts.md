# Озвучка (скрипт `tools/tts.py`)
Берёт закадровый текст из `lang/story_NN.ru.json` (только реплики диктора из сцен) и делает аудио.

## Установка (один раз)
Silero (офлайн, бесплатно, рекомендуется): `pip install torch` (CPU-версия подойдёт), нужен ffmpeg только при `--rate`.
Edge TTS (запасной, нужен интернет): `pip install edge-tts` и ffmpeg.

## Команды (из корня репозитория)
1. Проба голосов: `python tools/tts.py --sample` → `audio/_sample/` (aidar, eugene, Dmitry).
2. Сюжет целиком: `python tools/tts.py --story 17 --voice aidar`
3. Одна сцена: `python tools/tts.py --story 17 --only s03`
4. Медленнее/быстрее: `--rate 0.92` / `--rate 1.08`. Другой движок: `--engine edge --voice ru-RU-DmitryNeural`.

## Результат в `audio/story_NN/`
- `lines/nXX.wav` — одна фраза = один файл.
- `scenes/story_NN_sXX.wav` — дорожка сцены: те же паузы, что в сценарии (старт 0.3 с, пауза между фразами 0.25 с).
- `timings.csv` — сцена, ключ, старт, длительность, текст. Реальная длительность озвучки может отличаться от ориентира сцены (15 симв/с) — сверяйте по `timings.csv`.
Папка `audio/` создаётся локально; решите сами, коммитить ли её.
