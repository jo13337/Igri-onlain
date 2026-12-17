# IgriOnlain • Website v0.4.0

Домашний фан-сайт на Flask, SQLite и Waitress. Предварительная версия для локального тестирования на Windows. Оригинальная главная осталась в index.html, сервер формирует каталог из БД. Для работы новых функций запускайте через HTTP. GitHub Pages не запускает Python.

## Первый запуск

1. Установите Python 3.14 x64 (также проверен Python 3.12) с Python Launcher и Git для Windows. Откройте папку проекта и запустите setup.bat. Если .venv314 уже создана и зависимости установлены, этот шаг можно пропустить.
2. В PowerShell из папки проекта выполните `.\.venv314\Scripts\python.exe create_admin.py`. Введите ник и дважды уникальный пароль длиной 10–200 символов. Ввод пароля невидим.
3. Запустите start.bat и откройте http://127.0.0.1:8080/ . Войдите через «Кабинет». Управление доступно по /admin.
4. Для остановки используйте stop.bat. Сохраняйте папки data и backups отдельно от исходников.

[Админка](ADMIN_GUIDE.md) • [Сборки](GAME_VERSIONS.md) • [Хостинг](HOSTING.md) • [Восстановление](ROLLBACK.md) • [Безопасность](SECURITY.md) • [План](TODO.md) • [Ход работ](PROGRESS.md)

## Проверки

`.\.venv314\Scripts\python.exe -m unittest` использует временную БД. Для проверки интерфейса нужны установленный Chrome и `.\.venv314\Scripts\python.exe -m pip install playwright`, затем `.\.venv314\Scripts\python.exe check_ui.py`. Проверяйте вывод JS ERROR, failed и размеры страницы. Оригинальные игры используют внешние CDN.

## Файлы

- index.html, site.js, config.js и style.css отвечают за главную. games-list.js и games/ служат источником первичного импорта.
- server.py запускает Waitress. core.py обслуживает аккаунты и сессии. catalog.py отвечает за игры, editor.py за админку, community.py за форум и баги, hub.py за клуб.
- desk.py управляет дополнительными настройками сайта, library.py синхронизирует избранное и оценки. migrations.py применяет новые шаги SQLite по одному разу. templates/player.html изолирует игры.
- check_update.py проверяет установку и возврат предыдущего состояния на Windows с локальными клонами Git и отключённым PyPI. Запускайте в среде с установленными requirements.txt. Для check_ui.py задайте FORMS_ONLY=1, чтобы пропустить загрузку внешних библиотек игр.
- host.py, *.bat и start_hidden.vbs управляют Windows-хостингом. create_admin.py создаёт владельца. requirements.txt и .env.example описывают окружение.
- test_site.py, test_editor.py, test_catalog.py, test_forum.py, test_host.py и check_ui.py содержат проверки.
