# Applied downstream patches: webui

Only currently applied maintainer differences from the exact official baseline are included.
Содержит только текущие применённые нами отличия от указанного официального upstream.
Mainstream-only commits, rejected proposals and reverted experiments are excluded.
Коммиты самого mainstream, неприменённые предложения и отменённые эксперименты исключены.

Official baseline: `58fb2453b301e1c62273ff6171c8a4ed1bed890d`. Downstream snapshot: `c0c42ce3c64e95c094d1c1fdec078277111fdcfe`.
Patches are already applied in this fork. Apply `series` only to a clean checkout of that exact baseline.
В этом форке патчи уже применены. `series` предназначен только для чистого checkout указанной базы.
Apply the numbered patches in the order listed in `series`. Each row describes one topic.
Накладывайте патчи в порядке файла `series`. Изменения в общих файлах остаются вместе.
The manifest records each patch’s exact file list and SHA256.

Assistant microphone/voice/VRM hooks, Strata/FreeLLM controls, scoped tool policy and protected browser handoff, plus fork dependency and locale adaptations.

| Order | Patch | Description | Files |
|---:|---|---|---:|
| 1 | [01-swarm.patch](01-swarm.patch) | Use the chat model as coordinator with up to five Kilo advisors, report each role and handle quotas. Default Ponytail in chat / Рой из пяти FreeLLM с выбором участников, ролями, статусами и заменой при лимите. Ponytail по умолчанию. | 5 |
| 2 | [02-socket-reconnect.patch](02-socket-reconnect.patch) | Resume tool dialogs only in the same user’s saved chat (#36424, #36429) / Восстанавливает вызовы инструментов только в сохранённом чате того же пользователя. | 1 |
| 3 | [03-dependencies.patch](03-dependencies.patch) | Pin compatible Python and frontend dependencies, including pypdf 7.4.2, and check optional API advisory scope / Закрепляет совместимые зависимости и pypdf 7.4.2, проверяет применимость предупреждений о необязательных функциях. | 16 |
| 4 | [04-free-llm.patch](04-free-llm.patch) | Add FreeLLM icons, generation defaults, master prompt and provider policy / Добавляет значки, параметры генерации, мастер-промпт и правила FreeLLM. | 8 |
| 5 | [05-strata-reasoning.patch](05-strata-reasoning.patch) | Add Strata reasoning controls and adaptive Mnemosyne profile selection / Добавляет настройки рассуждений Strata и адаптивный выбор профиля Mnemosyne. | 9 |
| 6 | [06-voice-avatars.patch](06-voice-avatars.patch) | Render model VRMs with bounded textures and wire voice call and avatar controls / Отображает VRM моделей с лимитами текстур и подключает настройки звонков и аватаров. | 11 |
| 7 | [07-protected-media.patch](07-protected-media.patch) | Load and download protected audio, video and files through authenticated requests and skip redundant direction updates (#36762) / Загружает защищённые аудио, видео и файлы с авторизацией. Убирает повторные обновления направления текста при стриминге. | 9 |
| 8 | [08-terminal-browser-access.patch](08-terminal-browser-access.patch) | Bind browser and watch tickets to the terminal owner, token and chat scope / Привязывает браузерные и файловые билеты к владельцу терминала, токену и чату. | 5 |
| 9 | [09-tools-and-subagents.patch](09-tools-and-subagents.patch) | Scope tool discovery to selected IDs and resolve subagents under the caller’s access rights. Preserve Unicode in tool descriptions (#36767) / Ограничивает инструменты выбранными ID и проверяет права вызывающего для субагентов. Сохраняет кириллицу в описаниях инструментов. | 8 |
| 10 | [10-audio-utf8.patch](10-audio-utf8.patch) | Write speech metadata and transcripts in UTF-8 on Windows / Записывает метаданные и расшифровки речи в UTF-8 на Windows. | 1 |
| 11 | [11-stream-append.patch](11-stream-append.patch) | Enable CPython in-place streaming append by default (#37225), including existing middleware adaptations / Включает дозапись фрагментов без полного копирования и сохраняет правки middleware. | 2 |
| 12 | [12-task-limits.patch](12-task-limits.patch) | Honor zero prompt and history limits (#37244) / Не подставляет запрос и историю при нулевом лимите. | 1 |
| 13 | [13-mcp-tls.patch](13-mcp-tls.patch) | Reuse the configured certificate context across MCP clients (#37218) / Повторно использует настройки TLS и сертификаты MCP до перезапуска. | 1 |
| 14 | [14-idle-automation.patch](14-idle-automation.patch) | Skip the empty scheduler commit (#37219, partial) / Пропускает пустой commit планировщика без заданий. | 1 |
| 15 | [15-tool-token-cache.patch](15-tool-token-cache.patch) | Cache tokenized tool descriptions (#37220) and keep Unicode results (#36767) / Кэширует токены описаний инструментов и сохраняет кириллицу. | 1 |
| 16 | [16-keyword-ranking.patch](16-keyword-ranking.patch) | Use built-in BM25 for search and tool matching (#36211) and preserve Unicode in batched results (#36767) / Встроенный BM25 для поиска и выбора инструментов. Сохраняет кириллицу в результатах. | 5 |
| 17 | [17-memory-learning.patch](17-memory-learning.patch) | Review opted-in saved turns and recall lessons across chats, review FreeLLM and swarm answers locally and share only fixed task checks (#36194) / Автоматическая память об ошибках и решениях между чатами, локальная проверка роя и FreeLLM, обезличенные подсказки для облака. | 3 |
| 18 | [18-ponytail.patch](18-ponytail.patch) | Add an importable Ponytail skill / Добавляет импортируемый навык Ponytail. | 1 |
| 19 | [19-native-json.patch](19-native-json.patch) | Build reviewed MeteorJSON for AVX1 and qualify native cache reuse / Собирает проверенную MeteorJSON для AVX1 и проверяет переиспользование нативного кэша. | 9 |
| 20 | [20-codex-resume.patch](20-codex-resume.patch) | Avoid replaying full Codex history on resume and verify the fork point (#37023) / Возобновляет длинные чаты Codex без выгрузки всех ходов и проверяет точку ветвления. | 1 |
| 21 | [21-chat-integration.patch](21-chat-integration.patch) | Integrate voice, tools and routing and reuse repeated chat images per request (#36197). Wire swarm controls and Ponytail. Continue after compaction and fix agent titles (#37056, #37112). Handle routing events, reasoning duration and empty completions (#36851, #36852, #36957) / Подключает голос, инструменты и маршрутизацию, повторно использует изображения внутри запроса. Подключает рой и Ponytail. Исправляет продолжение после сжатия контекста и заголовки чатов агентов. Обрабатывает события маршрутизатора, длительность рассуждения и пустые ответы. | 23 |
| 22 | [22-localization.patch](22-localization.patch) | Translate fork controls and localize generated UI content / Переводит настройки форка и локализует содержимое интерфейса. | 5 |
| 23 | [23-package-assets.patch](23-package-assets.patch) | Adjust WebUI package hooks, Vite build and bundled browser assets / Адаптирует упаковку WebUI, сборку Vite и ресурсы браузера. | 5 |
| 24 | [24-portable-install.patch](24-portable-install.patch) | Provide portable build commands and the fork installer / Добавляет команды переносимой сборки и установщик. | 4 |
| 25 | [25-ci-build.patch](25-ci-build.patch) | Pin toolchains and package inputs, and run the fork build and publication checks / Закрепляет инструменты и входы сборки, запускает проверки пакетов и публикации. | 10 |
| 26 | [26-upstream-regressions.patch](26-upstream-regressions.patch) | Exercise adapted upstream contracts and regression fixtures / Проверяет адаптированные контракты upstream и сценарии регрессий. | 5 |
| 27 | [27-project-docs.patch](27-project-docs.patch) | Document fork setup, support and license terms / Описывает установку, поддержку и условия лицензирования форка. | 1 |
| 28 | [28-fork-records.patch](28-fork-records.patch) | Record fork changes, upstream reviews and qualification measurements / Хранит журнал изменений, разбор upstream и результаты проверок. | 3 |
| 29 | [29-runtime.patch](29-runtime.patch) | Local runtime, integration, security, dependency and platform adaptations / Наши изменения работы, интеграций, безопасности и платформ. | 2 |
| 30 | [30-build.patch](30-build.patch) | Our reproducible build, toolchain and CI recipes / Наши сборочные рецепты, toolchain и CI. | 1 |
