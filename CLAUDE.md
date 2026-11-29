# Português Arretado

Семейный тренажёр бразильского португальского. **У Кристины iPhone: главная версия веб-приложение** https://sundirection-cpu.github.io/portugues-arretado/ (Safari → «Поделиться» → «На экран Домой»). Android-APK оставлен для семьи. Внутри слова с интервальным повторением, времена, грамматика, сленг и культура Пернамбуку, семейный рейтинг.

**Цель:** учиться каждый день с телефона, прогресс не теряется.

**Устройство:** одна страница `app/assets/index.html` в Android-обёртке (`app/src/pt/arretado/MainActivity.java`).
- Прогресс хранится в телефоне (localStorage WebView), у каждого члена семьи свой профиль.
- Озвучка через голос Android (`AndroidTTS`), микрофон через распознавание речи Android (`AndroidMic`).
- С версии 1.1 Claude не используется совсем (раньше была облачная база и диктовка claude.ai, в версии-артефакте прогресс не сохранялся).

**Сборка для iPhone:** после правок в `app/assets/index.html` запустить `python3 make_web.py`, он собирает папку `docs/` (GitHub Pages, работает без интернета через sw.js), потом закоммитить и запушить.

**Сборка APK:** `./build.sh` → `PortuguesArretado.apk`. Ключ `release.keystore` и `.keystore-pass` не терять: без них обновление не встанет поверх старой версии. При новой версии поднимать `versionCode` и `versionName` в `AndroidManifest.xml`.

**Ссылки:** репозиторий `sundirection-cpu/portugues-arretado`, APK в Releases.

**Версии:** 1.0 (2026-11-15, `PortuguesArretado-1.0.apk`), 1.1 (2026-11-28, без Claude, рабочий микрофон, `patch_1_1.py`).

**Статус:** 2026-11-28 веб-версия для iPhone выложена, ждёт установки на телефон Кристины. Прогресс из версии в claude.ai не переносится.
