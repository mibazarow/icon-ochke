## Генерация оффлайн-бандла иконок

Скрипт `generate-offline-bundle.js` собирает JSON‑файлы из `icon-sets/json` и создаёт файл `offline-icons.js` в корне репозитория.

Использование:

```bash
# Убедитесь, что вы уже клонировали icon-sets (папка icon-sets/json должна существовать)
node scripts/generate-offline-bundle.js
```

Результат можно подключить в приложении перед загрузкой компонентов Iconify:

```html
<script src="/offline-icons.js"></script>
<!-- затем ваш код, импортирующий iconify-icon или компоненты -->
```

Внимание: файл `offline-icons.js` может быть очень большим при генерации для всех наборов.
