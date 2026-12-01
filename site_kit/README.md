# site_kit — набор для сайта-приложения к каналу

Готовые материалы, чтобы переносить героев и стиль на сайт, **не разбираясь в движке**.
Всё сгенерировано движком этого репозитория (`tools/export_sprites.js` + `tools/key_sprites.py`).

## Что внутри
- `png/` — прозрачные PNG: герои `eng_*`, `bld_*` в позах (idle, wave, point, present, hands_up, shrug, facepalm, think, arms_cross, hips, cheer, measure), лица-эмоции `*_face_<эмоция>` (neutral, happy, laugh, surprised, worried, smug, confused), кот `cat17` (сидит), `cat_hat` (в каске-инспектор), `cat_lie` (лежит). Обрезаны по контенту, отступ 10 px, высота героя ≈ 560 px (при желании уменьшайте в CSS).
- `STYLE.md` — токены стиля (цвета, обводка, шрифт).
- `HANDOFF_PROMPT.md` — готовый промпт для дизайн-чата.

## Как пересобрать/добавить позу
```
cd /путь/к/multtt && python3 -m http.server 8765 &
NODE_PATH=$(npm root -g) node tools/export_sprites.js   # рендер на хромакее
python3 tools/key_sprites.py                              # вырезание фона
```
Список поз и эмоций правится в начале `tools/export_sprites.js` (все позы: `docs/ai2_animator.md`, строки «Позы/Эмоции»).
