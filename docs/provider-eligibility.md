# FreeLLM

Места среди проверенных бесплатных маршрутов Kilo по Artificial Analysis Intelligence Index v5.1.1 на 1 января 2027 года. Лимит общий для IP — 200 запросов в час.

| Место | Модель | Баллы |
| --- | --- | --- |
| 1 | [Upstage Solar Mini 4.5](https://artificialanalysis.ai/models/solar-mini-4-5) | 23 |
| 2 | [Reflection Beam 1.0 Contributor](https://artificialanalysis.ai/models/reflection-beam/) | 15 |
| — | [Particle-1](https://particle.ai/blog/introducing-particle-1) | нет подтверждённой оценки |
| — | [NVIDIA Nemotron 3.5 Lightning](https://artificialanalysis.ai/models/nemotron-3-5-lightning) | нет оценки v5.1.1 |
| — | [NVIDIA Nemotron 3 Nano Omni](https://artificialanalysis.ai/models/nemotron-3-nano-omni-30b-a3b) | нет оценки v5.1.1 |

Три дополнительных участника без места. У Super VL шлюз несколько раз вернул HTTP 503, поэтому её роль передана Particle-1. Возможны временные ограничения Kilo.

Reflection может использовать запросы и ответы для улучшения моделей. Не отправляйте конфиденциальные данные.

У каждого маршрута подтверждены нулевые тарифы и ответ на синтетический запрос без аккаунта и ключа. Условия Kilo допускают использование запросов для улучшения моделей. Отправляйте только данные, которые можно передавать поставщикам. [Условия Kilo](https://kilo.ai/docs/gateway/models-and-providers)

## Профили для текста

| Модель | Temperature | Top P | Лимит ответа |
| --- | ---: | ---: | ---: |
| [Solar Mini](https://console.upstage.ai/api/chat) | 1 | — | 8192 |
| [Beam](https://huggingface.co/reflection/Beam-1.0-501B-A23B/blob/main/generation_config.json) | 0.7 | — | 8192 |
| Particle-1 | 0.6 | 0.95 | 8192 |
| [Lightning](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 1 | 0.95 | 16000 |
| [Nano Omni](https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16) | 0.6 | 0.95 | 20480 |

Для Solar и Beam Kilo не объявляет Top P. Лимиты ответа выбраны для этого профиля. Параметры Particle-1 выбраны локально и проверены на Kilo. В рое действуют отдельные короткие лимиты заметок.
