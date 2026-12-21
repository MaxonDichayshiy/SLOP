# Slopchik на Linux: установка и использование

## 1. Установка (два способа, хватит одного)

**Способ А. Готовая программа, Python не нужен.** Файл `slop-linux-x86_64` из архива:
```
chmod +x slop-linux-x86_64
mkdir -p ~/.local/bin
cp slop-linux-x86_64 ~/.local/bin/slop
```
**Способ Б. Через Python 3.10+** (на Arch он уже есть: `python --version`):
```
unzip slopchik.zip && cd slopchik        # нет unzip: sudo pacman -S unzip   (или python -m zipfile -e slopchik.zip .)
python3 install.py
```
Оба способа кладут команду `slop` в `~/.local/bin`. Если после этого `slop` не находится, добавь папку в PATH (один раз) и открой терминал заново:
```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc      # для zsh: ~/.zshrc
```
Проверка: `slop doctor` должен закончиться словами «всё хорошо».

## 2. Как пользоваться
```
slop                      интерактивный режим: вводишь строки, сразу видишь результат
slop программа.slop       запустить файл (аргументы после имени: slop программа.slop арг1 арг2)
slop new моя_утилита      создать заготовку
slop build программа.slop превратить в быструю программу без Python (нужен gcc: sudo pacman -S gcc)
slop test                 прогнать тесты (в папке проекта)
```
Свою программу можно сделать обычной командой Linux: первой строкой файла напиши `#!/usr/bin/env slop`, потом:
```
chmod +x утилита.slop
cp утилита.slop ~/.local/bin/утилита          # теперь «утилита» работает из любой папки
```

## 3. Готовая полезная программа: учёт расходов `rashody`
Файл `examples/apps/rashody.slop` (около 280 строк на Слопе). Установи как команду:
```
cp examples/apps/rashody.slop ~/.local/bin/rashody && chmod +x ~/.local/bin/rashody
```
Пользуйся:
```
rashody add 350 еда обед в столовой      # добавить трату (сумма, категория, заметка)
rashody add 1200,50 транспорт проездной  # копейки через запятую или точку
rashody list                             # последние 10 записей (rashody list 30 — больше)
rashody today                            # что потрачено сегодня
rashody report                           # отчёт за месяц: итого, среднее в день, категории, крупнейшие траты
rashody report 2026-11                   # отчёт за другой месяц
rashody del 3                            # удалить запись №3 из list
```
Данные лежат в обычном текстовом файле `~/.rashody.txt` (строка: время|копейки|категория|заметка). Его можно открыть редактором, копировать, класть в облако. Другой файл: `RASHODY_FILE=~/работа.txt rashody report`.
Без установки команды: `slop examples/apps/rashody.slop add 350 еда`.

## 4. Если что-то не так
| Симптом | Что сделать |
|---|---|
| `slop: command not found` | PATH: см. раздел 1; или запускай `~/.local/bin/slop` |
| `Permission denied` | `chmod +x файл` |
| `slop build`: «no C compiler found» | `sudo pacman -S gcc` (Ubuntu: `sudo apt install gcc`) |
| ошибка в твоей программе | прочитай строку, колонку и `hint:`, они говорят, что исправить |
| хочешь удалить | `rm ~/.local/bin/slop ~/.local/bin/rashody` (данные `~/.rashody.txt` остаются) |
