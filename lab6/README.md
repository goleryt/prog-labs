# Запуск игры из лабораторной 6 на Windows

## Подготовка при первом запуске

В PowerShell из корня репозитория создай окружение и установи зависимости. Если `.venv` уже настроена, переходи к запуску API.

```powershell
cd "$env:USERPROFILE\tech-prog-labs"
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
```

Скачай готовый [клиент преподавателя](https://github.com/tidbid-kt/tech-prog-2026/blob/main/labs/laba6/camp-client.zip) и распакуй его в `Downloads\lab6-camp-client`. Файл `start.mjs` должен лежать в этой папке рядом с `dist`. Для запуска клиента нужен Node.js 18 или новее.

## Окно PowerShell 1 — API

```powershell
cd "$env:USERPROFILE\tech-prog-labs"
.\.venv\Scripts\python.exe -m uvicorn lab6.app:app --host 127.0.0.1 --port 8080
```

Swagger UI доступен по адресу [http://127.0.0.1:8080/docs](http://127.0.0.1:8080/docs).

## Окно PowerShell 2 — фронтенд

Если `node` доступен в PowerShell, запусти клиент так:

```powershell
cd "$env:USERPROFILE\Downloads\lab6-camp-client"
node start.mjs
```

Если PowerShell пишет, что команда `node` не найдена, используй полный путь к Node.js из установленного Codex. Эта команда запускается из любой папки:

```powershell
& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe" "$env:USERPROFILE\Downloads\lab6-camp-client\start.mjs"
```

Если этого файла `node.exe` нет, установи [Node.js](https://nodejs.org/en/download), открой новое окно PowerShell и запусти `node start.mjs`.

Оставь оба процесса запущенными и открой [игру](http://127.0.0.1:3000/). Остановить каждый процесс можно через `Ctrl+C` в его окне.

## Тесты и консольная версия

Из корня репозитория:

```powershell
.\.venv\Scripts\python.exe -m pytest lab6/tests -v
.\.venv\Scripts\python.exe -m lab6.main
```

Тесты запускаются без Uvicorn. API сохраняет героев в `saves/api-heroes.json`, консольная игра — в `saves/heroes.json`.
