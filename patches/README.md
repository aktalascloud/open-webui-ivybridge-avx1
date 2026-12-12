# Applied downstream patches: webui

Only currently applied maintainer differences from the exact official baseline are included.
Содержит только текущие применённые нами отличия от указанного официального upstream.
Mainstream-only commits, rejected proposals and reverted experiments are excluded.
Коммиты самого mainstream, неприменённые предложения и отменённые эксперименты исключены.

Official baseline: `58fb2453b301e1c62273ff6171c8a4ed1bed890d`. Downstream snapshot: `39c2fa8ee75ec2196ee6369944425b7e1bc2bc77`.
Patches are already applied in this fork. Apply `series` only to a clean checkout of that exact baseline.
В этом форке патчи уже применены. `series` предназначен только для чистого checkout указанной базы.
Apply the numbered patches in the order listed in `series`. Each row describes one topic.
Накладывайте патчи в порядке файла `series`. Изменения в общих файлах остаются вместе.
The manifest records each patch’s exact file list and SHA256.

Assistant microphone/voice/VRM hooks, Strata/FreeLLM controls, scoped tool policy and protected browser handoff, plus fork dependency and locale adaptations.

| Order | Patch | Description | Files |
|---:|---|---|---:|
| 1 | [01-dependencies.patch](01-dependencies.patch) | Pin compatible Python and frontend dependencies, including OAuthlib 4.0.1 / Закрепляет совместимые зависимости и исправленный OAuthlib 4.0.1. | 16 |
| 2 | [02-free-llm.patch](02-free-llm.patch) | Add the FreeLLM provider catalog, request policy and connection preset / Добавляет каталог FreeLLM, правила запросов и шаблон подключения. | 8 |
| 3 | [03-strata-reasoning.patch](03-strata-reasoning.patch) | Add Strata reasoning controls and adaptive Mnemosyne profile selection / Добавляет настройки рассуждений Strata и адаптивный выбор профиля Mnemosyne. | 9 |
| 4 | [04-voice-avatars.patch](04-voice-avatars.patch) | Render model VRMs with bounded textures and wire voice call and avatar controls / Отображает VRM моделей с лимитами текстур и подключает настройки звонков и аватаров. | 11 |
| 5 | [05-protected-media.patch](05-protected-media.patch) | Load and download protected audio, video and files through authenticated requests / Загружает защищённые аудио, видео и файлы с авторизацией. | 8 |
| 6 | [06-terminal-browser-access.patch](06-terminal-browser-access.patch) | Bind browser and watch tickets to the terminal owner, token and chat scope / Привязывает браузерные и файловые билеты к владельцу терминала, токену и чату. | 5 |
| 7 | [07-tools-and-subagents.patch](07-tools-and-subagents.patch) | Scope tool discovery to selected IDs and resolve subagents under the caller’s access rights / Ограничивает инструменты выбранными ID и проверяет права вызывающего для субагентов. | 8 |
| 8 | [08-audio-utf8.patch](08-audio-utf8.patch) | Write speech metadata and transcripts in UTF-8 on Windows / Записывает метаданные и расшифровки речи в UTF-8 на Windows. | 1 |
| 9 | [09-keyword-ranking.patch](09-keyword-ranking.patch) | Use built-in BM25 for search and tool matching (#36211) / Встроенный BM25 для поиска и выбора инструментов. | 6 |
| 10 | [10-memory-learning.patch](10-memory-learning.patch) | Review memories in the background and keep complete entries (#36194) / Фоновое обучение и сохранение целых записей памяти. | 2 |
| 11 | [11-ponytail.patch](11-ponytail.patch) | Add an importable Ponytail skill / Добавляет импортируемый навык Ponytail. | 1 |
| 12 | [12-native-json.patch](12-native-json.patch) | Build reviewed MeteorJSON for AVX1 and qualify native cache reuse / Собирает проверенную MeteorJSON для AVX1 и проверяет переиспользование нативного кэша. | 9 |
| 13 | [13-chat-integration.patch](13-chat-integration.patch) | Integrate voice, tools and routing and reuse repeated chat images per request (#36197) / Подключает голос, инструменты и маршрутизацию, повторно использует изображения внутри запроса. | 24 |
| 14 | [14-localization.patch](14-localization.patch) | Translate fork controls and localize generated UI content / Переводит настройки форка и локализует содержимое интерфейса. | 5 |
| 15 | [15-package-assets.patch](15-package-assets.patch) | Adjust WebUI package hooks, Vite build and bundled browser assets / Адаптирует упаковку WebUI, сборку Vite и ресурсы браузера. | 5 |
| 16 | [16-portable-install.patch](16-portable-install.patch) | Provide portable build commands and the fork installer / Добавляет команды переносимой сборки и установщик. | 4 |
| 17 | [17-ci-build.patch](17-ci-build.patch) | Pin toolchains and package inputs, and run the fork build and publication checks / Закрепляет инструменты и входы сборки, запускает проверки пакетов и публикации. | 10 |
| 18 | [18-upstream-regressions.patch](18-upstream-regressions.patch) | Exercise adapted upstream contracts and regression fixtures / Проверяет адаптированные контракты upstream и сценарии регрессий. | 5 |
| 19 | [19-project-docs.patch](19-project-docs.patch) | Document fork setup, support and license terms / Описывает установку, поддержку и условия лицензирования форка. | 1 |
| 20 | [20-fork-records.patch](20-fork-records.patch) | Record fork changes, upstream reviews and qualification measurements / Хранит журнал изменений, разбор upstream и результаты проверок. | 3 |
| 21 | [21-runtime.patch](21-runtime.patch) | Local runtime, integration, security, dependency and platform adaptations / Наши изменения работы, интеграций, безопасности и платформ. | 2 |
| 22 | [22-build.patch](22-build.patch) | Our reproducible build, toolchain and CI recipes / Наши сборочные рецепты, toolchain и CI. | 1 |
