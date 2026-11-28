# Português Arretado

Семейный тренажёр бразильского португальского для Android. Внутри слова с интервальным повторением, времена, грамматика, сленг и культура Пернамбуку, семейный рейтинг.

**Цель:** учиться каждый день с телефона, прогресс не теряется.

**Устройство:** одна страница `app/assets/index.html` в Android-обёртке (`app/src/pt/arretado/MainActivity.java`).
- Прогресс хранится в телефоне (localStorage WebView), у каждого члена семьи свой профиль.
- Озвучка через голос Android (`AndroidTTS`), микрофон через распознавание речи Android (`AndroidMic`).
- С версии 1.1 Claude не используется совсем (раньше была облачная база и диктовка claude.ai, в версии-артефакте прогресс не сохранялся).

**Сборка:** `./build.sh` → `PortuguesArretado.apk`. Ключ `release.keystore` и `.keystore-pass` не терять: без них обновление не встанет поверх старой версии. При новой версии поднимать `versionCode` и `versionName` в `AndroidManifest.xml`.

**Ссылки:** репозиторий `sundirection-cpu/portugues-arretado`, APK в Releases.

**Версии:** 1.0 (2026-11-15, `PortuguesArretado-1.0.apk`), 1.1 (2026-11-28, без Claude, рабочий микрофон, `patch_1_1.py`).

**Статус:** 1.1 выложена в Releases, ждёт установки на телефон.
