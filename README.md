# Open WebUI for Ivy Bridge · AVX1

[Русский](#русский) · [Release / Скачать](https://github.com/aktalascloud/open-webui-ivybridge-avx1/releases/latest) · [Guide / Документация](patches/README.md) · [Evidence / Данные](https://github.com/aktalascloud/open-webui-ivybridge-avx1/blob/97ef89cab11eb39ffd34a0183eefd5b7f45d83db/.avx1/measurements/latest.json) · [Upstream](https://github.com/open-webui/open-webui)

Self-host Open WebUI on older Windows x64 PCs. The Ivy Bridge build adds Russian localization and integrates agent tools, MCP and local model servers.

**Quick start.** Extract the Windows ZIP and run `Install.cmd`. For a source build, use `Build.cmd status` and `Build.cmd build` with Python 3.12+, Git and GitHub CLI. [Applied patches](patches/README.md).

Import [Ponytail](skills/ponytail/SKILL.md) under Workspace → Skills. Chat selects this active skill by default, even with no advisors. Toggle it under **Рой** (Swarm).

Use **Рой** to select up to five FreeLLM advisors with the current chat model as coordinator. Solar analyzes, Beam critiques, Particle-1 verifies, Lightning designs and Nano Omni edits. Local models are never listed as advisors. The coordinator cannot also be an advisor. Only the current text is sent to advisors. Kilo providers may train on it. The coordinator gets their notes and the usual chat context. Expand the status history for reports. On HTTP 429, a responding advisor can finish from the current request and its own note. Kilo quotas may be shared. [Free models](docs/provider-eligibility.md).

Enable **Learn from chats** under Settings → Personalization to let the selected chat model review durable memories periodically. Each saved turn is reviewed automatically. Lessons from feedback and process results are recalled in relevant future chats. Temporary chats are excluded. FreeLLM and swarm reviews run locally via the loopback OpenAI connection for `qwen4-main` (override with `OWUI_MEMORY_REVIEW_MODEL`). Without it, review stops. External models can receive only fixed task checks selected from reviewed lessons, never stored memory text. This does not anonymize the messages or files you send. This updates memory entries without retraining the model.

**Evidence.** Five paired in-memory SQLite trials for the file listing path gave a median 92.08 → 4.98 ms on a 160-file fixture. This measures one query path with the source revisions listed in the report.

## Русский

Самостоятельный запуск Open WebUI на старых Windows x64. Сборка для Ivy Bridge добавляет русский интерфейс и интеграции с инструментами агентов, MCP и локальными серверами моделей.

**Запуск.** Распакуйте ZIP для Windows и запустите `Install.cmd`. Для сборки из исходников выполните `Build.cmd status` и `Build.cmd build` с Python 3.12+, Git и GitHub CLI. [Патчи](patches/README.md).

Импортируйте [Ponytail](skills/ponytail/SKILL.md) в разделе «Рабочая область → Навыки». Чат по умолчанию использует активный навык даже без агентов. Переключатель находится в меню **Рой**.

В меню **Рой** отметьте до пяти помощников FreeLLM. Ответ собирает текущая модель чата. Solar — аналитик, Beam — критик, Particle-1 — проверяющий, Lightning — архитектор, Nano Omni — редактор. Локальных моделей нет в списке помощников. Основная модель координирует остальных. Агентам отправляется текст текущего сообщения без истории и вложений. Kilo может использовать его для обучения. Координатор получает заметки агентов и обычный контекст чата. Разверните историю статусов для просмотра отчётов. При HTTP 429 ответивший агент может продолжить по текущему запросу и своей заметке. Лимит Kilo может быть общим. [Бесплатные модели](docs/provider-eligibility.md).

В настройках персонализации включите «Учиться на диалогах», чтобы выбранная модель периодически обновляла долговременную память. После каждого ответа фоновая проверка учитывает ваши уточнения и результаты команд. В подходящих чатах модель получает прошлые ошибки и подтверждённые решения. Временные чаты исключены. Ответы FreeLLM и роя проверяет локальная модель `qwen4-main` (настройка `OWUI_MEMORY_REVIEW_MODEL`) через подключение на этом компьютере. Без неё проверка пропускается. Облачным моделям из памяти доступны лишь готовые обезличенные рекомендации по задаче. Сами отправляемые сообщения и файлы не обезличиваются. Обновляются записи памяти, веса модели остаются прежними.

**Проверка.** В пяти парных тестах SQLite в памяти медиана получения списка из 160 файлов сократилась с 92,08 до 4,98 мс. Отчёт относится к одному пути запроса и содержит ревизии исходников.

[All projects / Все проекты](https://github.com/aktalascloud)
