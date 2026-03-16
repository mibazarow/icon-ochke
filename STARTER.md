# Iconify Offline Explorer — Запуск и остановка

## Запуск

```bash
cd /Users/mb/Documents/TOOLS/REPO_GITS/iconify
python3 -m http.server 5173
```

Открыть в браузере: **http://localhost:5173/offline-icons.html**

## Остановка

В терминале где запущен сервер — нажать `Ctrl+C`.

## Если нужно запустить в фоне

```bash
python3 -m http.server 5173 &
```

Остановить фоновый процесс:

```bash
kill $(lsof -ti :5173)
```

## Примечания

- Никаких сборок не нужно — всё работает прямо из файлов репозитория.
- Данные иконок берутся из `icon-sets/json/` (клонировано в репо).
- Если `icon-sets/` отсутствует:

```bash
git clone https://github.com/iconify/icon-sets.git icon-sets
```
