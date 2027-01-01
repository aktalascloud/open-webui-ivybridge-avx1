# Open WebUI · Windows x64 · Ivy Bridge AVX1

[Скачать · Download](https://github.com/aktalascloud/open-webui-ivybridge-avx1/releases/latest) · [English](#english) · [Патчи · Patches](patches/README.md) · [Upstream](https://github.com/open-webui/open-webui) · [License](LICENSE)

## Русский

Распакуйте ZIP, запустите `Install.cmd` и откройте [WebUI](http://127.0.0.1:8080/). Для сборки на Ivy Bridge используется MeteorJSON с AVX, F16C, O3 и LTO. AVX2, FMA и PGO отключены. Патчи ускоряют обработку JSON, поиск инструментов и сборку потоковых ответов. Скорость генерации зависит от сервера модели.

- **Опыт** → Настройки → Персонализация. Включите память и обучение. Папка чата или рабочий каталог определяют проект. Общие сведения и опыт проекта хранятся локально в SQLite FTS5 и Markdown. Подключаются уже загруженные локальные эмбеддинги. Сжатие закрепляет наблюдения. Для навыка нужны три подтверждения в разных чатах. Сбой снимает навык.
- **Рой** → выберите до пяти помощников. Solar анализирует, Beam критикует, Particle-1 проверяет, Lightning проектирует, Nano Omni редактирует. Ответ собирает выбранная модель чата. В меню можно отключить [Ponytail](skills/ponytail/SKILL.md).
- **Приватность** → помощникам передаётся текущий текст без файлов и истории. Из памяти в облако передаются только типовые подсказки. Сам запрос может содержать личные данные. Поставщики могут его хранить. [Модели, параметры и общий лимит Kilo](docs/provider-eligibility.md).

## English

Extract the ZIP, run `Install.cmd` and open [WebUI](http://127.0.0.1:8080/). MeteorJSON targets Ivy Bridge with AVX, F16C, O3 and LTO. AVX2, FMA and PGO are off. JSON, tool lookup and stream processing optimizations do not measure inference speed.

- **Experience** under Settings → Personalization uses local SQLite FTS5, optional local embeddings and Markdown. Chat folders or working directories separate projects. Compaction commits observations. Three confirmations in separate chats promote a skill. Failure revokes it.
- **Swarm** uses the selected chat model to coordinate up to five [FreeLLM advisors](docs/provider-eligibility.md). Advisors receive current text without attachments or history. Cloud memory hints are fixed generic checks. Providers may retain the submitted text. Toggle Ponytail in the swarm menu.

## Сборка · Build

Python 3.12+, Git, GitHub CLI · `Build.cmd status` → `Build.cmd build`

Патчи уже применены. Для воспроизведения начните с [официальной базы](https://github.com/open-webui/open-webui/tree/58fb2453b301e1c62273ff6171c8a4ed1bed890d) и следуйте [порядку](patches/series). [Манифест](patches/manifest.json) содержит пути и SHA-256.

Patches are already applied. Replay [series](patches/series) only on the pinned upstream commit. The manifest lists files and checksums.

[Проверенный релиз · Verified release](https://github.com/aktalascloud/open-webui-ivybridge-avx1/releases/tag/daily-20270101-23005aec) · [Source 23005aec8](https://github.com/aktalascloud/open-webui-ivybridge-avx1/tree/23005aec88680e09363390283750cc9d94291c2c) · [CI](https://github.com/aktalascloud/open-webui-ivybridge-avx1/actions/runs/53162210778)

SHA-256 · `b56e70cf69f65317f506dc8691fa7d554832fb369693684328eab7f74df011bd`
