# **Шпаргалка: виртуальные окружения и зависимости Python**

## **1. Виртуальные окружения (**`venv`**)**

### **Linux / macOS**

```
# Посмотреть, какой Python используется сейчас
which python

# Создать виртуальное окружение в папке .myvenv
python -m venv ./.myvenv

# То же самое, но с явным вызовом python3
python3 -m venv ./.myvenv

# Активировать виртуальное окружение
source ./.myvenv/bin/activate

# Выйти из виртуального окружения
deactivate
```

### **Windows (CMD)**

```
REM Активировать виртуальное окружение
.\.venv\Scripts\activate
```

### **Windows (PowerShell)**

```
# Активировать виртуальное окружение
.\.venv\Scripts\Activate.ps1

# Выйти из виртуального окружения
deactivate
```

**Важно:** название папки при создании и активации должно совпадать (`.venv` или `.myvenv`).

## **2. PIP: управление библиотеками**

```
# Посмотреть список установленных библиотек
pip list

# Посмотреть информацию о библиотеке requests
pip show requests

# Установить библиотеку requests
pip install requests

# Удалить библиотеку requests
pip uninstall requests

# Установить конкретную версию библиотеки
pip install requests==2.31.0

# Обновить библиотеку до последней доступной версии
pip install --upgrade requests
```

## **3. PIP: файл requirements.txt**

```
# Сохранить установленные библиотеки и их версии в файл
pip freeze > requirements.txt

# Установить библиотеки из файла requirements.txt
pip install -r ./requirements.txt
```

`requirements.txt` содержит список зависимостей проекта с указанием версий.

## **4. Poetry: установка**

### **Linux / macOS**

```
# Скачать и запустить установщик Poetry
curl -sSL https://install.python-poetry.org | python3 -
```

### **Windows (PowerShell)**

```
# Скачать и запустить установщик Poetry
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

## **5. Poetry: создание проекта**

```
# Создать новый Python-проект
poetry new new_project

# Настроить Poetry в существующем проекте
poetry init

# Посмотреть информацию о виртуальном окружении проекта
poetry env info
```

## **6. Poetry: управление зависимостями**

```
# Добавить библиотеку requests в проект
poetry add requests

# Посмотреть список установленных зависимостей
poetry show

# Посмотреть информацию о конкретной библиотеке
poetry show requests

# Посмотреть дерево зависимостей проекта
poetry show --tree

# Обновить конкретную библиотеку
poetry update rich

# Обновить все зависимости с учётом ограничений проекта
poetry update

# Удалить библиотеку из проекта
poetry remove rich
```

## **7. Poetry: установка и синхронизация**

```
# Установить зависимости проекта
poetry install

# Синхронизировать окружение с poetry.lock, удалив лишние пакеты
poetry sync
```

## **8. Poetry: группы зависимостей**

В Poetry можно разделять библиотеки по группам. Например, основные зависимости приложения и дополнительные инструменты для разработки.

```
# Добавить библиотеку ruff в группу link
poetry add --group link ruff

# Установить только основные зависимости (main)
poetry install --only main

# Установить только зависимости группы link
poetry install --only link

# Установить основные зависимости вместе с группой link
poetry install --with link

# Установить зависимости без группы link
poetry install --without link
```

