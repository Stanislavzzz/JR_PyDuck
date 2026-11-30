https://git-scm.com/downloads

brew install git
sudo apt install git

# Проверка версии
git --version

# Настройки Гита - делается 1 раз на ПК
git config --global user.name "Bob"
git config --global user.email "Bob@mail.com"

# Проверка настроек
git config --global --list

# Ссылка на шаблонные .gitignore
https://www.toptal.com/developers/gitignore

# Инициализация проекта git
git init

# Проверка статуса
git status

# Добавили файл для отслеживания
git add ./.gitignore

# Сделали коммит
git commit -m "Initial project"

# Посмотреть историю
git log

# Посмотреть историю в одну строку
git log --oneline

git rm --cached <файл>

# Добавить все файлы для отслеживания
git add .

# Сделали коммит
git commit -m "Add all project"

# Вернуться к коммиту
git checkout b709152

# Просмотреть ветки
git branch

# Переключиться на ветку
git checkout main

# Ссылка на github
github.com
