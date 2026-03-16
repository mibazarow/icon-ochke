# Сборка ICON-OCHKI для Windows

## Контекст

Приложение: **ICON-OCHKI** — Tauri 2 десктоп-приложение (офлайн-браузер иконок Iconify).  
Исходники: `TAURI2_APP/` в корне этого репозитория.  
Сборка под Windows **обязательно выполняется на Windows-машине** — кросс-компиляция с macOS/Linux не поддерживается Tauri из-за зависимости от нативного WebView2.

---

## Требования к среде (установить последовательно)

### 1. Microsoft Visual Studio Build Tools 2022

Скачать: https://aka.ms/vs/17/release/vs_buildtools.exe  
При установке выбрать workload: **"Desktop development with C++"**  
Обязательные компоненты: MSVC v143, Windows 11 SDK (10.0.22621 или новее).

### 2. WebView2 Runtime

На Windows 11 уже предустановлен.  
На Windows 10: https://developer.microsoft.com/en-us/microsoft-edge/webview2/  
Установить Evergreen Bootstrapper.

### 3. Rust

```powershell
winget install Rustlang.Rust.MSVC
```

Или через https://rustup.rs — выбрать toolchain `stable-x86_64-pc-windows-msvc`.  
После установки перезапустить терминал и проверить:

```powershell
rustc --version
cargo --version
```

### 4. Node.js (не обязателен для этого проекта, но нужен для tauri-cli через npm)

```powershell
winget install OpenJS.NodeJS.LTS
```

### 5. Tauri CLI

```powershell
cargo install tauri-cli --version "^2"
```

Проверить:

```powershell
cargo tauri --version
```

---

## Клонирование репозитория

```powershell
git clone https://github.com/iconify/iconify.git
cd iconify
```

> Если репо приватное или локальное — скопировать папку `TAURI2_APP/` и `icon-sets/` на Windows-машину любым способом (USB, scp, архив).

### Структура, которая должна существовать перед сборкой

```
iconify/
├── TAURI2_APP/
│   ├── dist/
│   │   └── index.html          ← фронтенд приложения
│   └── src-tauri/
│       ├── src/
│       │   ├── main.rs
│       │   └── lib.rs
│       ├── icons/              ← иконки приложения (уже сгенерированы)
│       ├── capabilities/
│       │   └── default.json
│       ├── build.rs
│       ├── Cargo.toml
│       └── tauri.conf.json
└── icon-sets/
    ├── collections.json
    └── json/
        └── *.json              ← ~229 файлов, ~400 MB, данные иконок
```

**Критично:** папка `icon-sets/` должна находиться в `iconify/icon-sets/` — именно на неё ссылается `tauri.conf.json` через относительный путь `../../icon-sets/`.  
Если `icon-sets/` отсутствует — клонировать отдельно:

```powershell
cd iconify
git clone https://github.com/iconify/icon-sets.git icon-sets
```

---

## Сборка

```powershell
cd iconify\TAURI2_APP\src-tauri
cargo tauri build
```

Сборка занимает **5–15 минут** при первом запуске (компиляция ~470 крейтов).  
При повторных сборках — 1–2 минуты (инкрементальная компиляция).

### Ожидаемый результат

```
Finished `release` profile [optimized] target(s)
Bundling ICON-OCHKI.exe (...)
Bundling ICON-OCHKI_0.1.0_x64-setup.exe (...)
Finished 2 bundles at:
  target/release/bundle/nsis/ICON-OCHKI_0.1.0_x64-setup.exe
  target/release/bundle/nsis/ICON-OCHKI_0.1.0_x64_en-US.msi   ← или .msi
```

Артефакты находятся в:

```
TAURI2_APP\src-tauri\target\release\bundle\nsis\
```

---

## Типичные ошибки и их исправление

### `error: linker 'link.exe' not found`

Причина: не установлен MSVC toolchain или Build Tools.  
Исправление:

```powershell
rustup toolchain install stable-x86_64-pc-windows-msvc
rustup default stable-x86_64-pc-windows-msvc
```

После установить Visual Studio Build Tools с компонентом C++ (см. шаг 1).

---

### `Error Failed to parse version '2.0' for crate 'tauri'`

Причина: tauri-cli пытается разобрать версию как semver без патча.  
Исправление: версии в `Cargo.toml` уже исправлены (`"2.0"`) — ошибка не должна возникать. Если возникает — обновить tauri-cli:

```powershell
cargo install tauri-cli --version "^2" --force
```

---

### `The configured frontendDist includes the src-tauri folder`

Причина: `frontendDist` в `tauri.conf.json` указывает на `"../"` вместо `"../dist"`.  
Исправление: в файле `TAURI2_APP/src-tauri/tauri.conf.json` строка `"frontendDist"` должна быть:

```json
"frontendDist": "../dist"
```

---

### `icon-sets/json/*.json not found` при бандлинге

Причина: отсутствует папка `icon-sets/` на два уровня выше `src-tauri/`.  
Проверить путь:

```powershell
dir ..\..\icon-sets\json\
```

Должно показать ~229 `.json` файлов. Если нет — клонировать (см. раздел выше).

---

### Антивирус блокирует сборку

Windows Defender или сторонний AV иногда удаляют скомпилированные `.exe` files как подозрительные (false positive).  
Добавить в исключения папку:

```
TAURI2_APP\src-tauri\target\
```

---

## Подпись приложения (опционально)

Без подписи Windows SmartScreen будет показывать предупреждение при запуске установщика.  
Для снятия предупреждения нужен Code Signing Certificate (OV/EV) от CA (DigiCert, Sectigo и др.).

Переменные окружения для подписи (задать перед `cargo tauri build`):

```powershell
$env:TAURI_SIGNING_PRIVATE_KEY = "path\to\key.pem"
$env:TAURI_SIGNING_PRIVATE_KEY_PASSWORD = "password"
```

Для разработки и внутреннего использования подпись не требуется — нажать «Подробнее → Всё равно запустить» в SmartScreen.

---

## Итоговые файлы для раздачи

| Файл                             | Назначение                            |
| -------------------------------- | ------------------------------------- |
| `ICON-OCHKI_0.1.0_x64-setup.exe` | NSIS-установщик (рекомендуется)       |
| `ICON-OCHKI_0.1.0_x64_en-US.msi` | MSI-пакет (для корпоративного деплоя) |

Оба файла самодостаточны — включают все данные иконок (~400 MB).  
Установщик разворачивает приложение в `%LOCALAPPDATA%\ICON-OCHKI\`.
