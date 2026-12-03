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
https://github.com

# Подключить удалённый репозиторий под именем origin
git remote add origin https://github.com/Stanislav-Wise/javarush_project.git

# Просмотреть подключённые удалённые репозитории и их адреса
git remote -v

# Принудительно переименовать текущую ветку в main
git branch -M main

# Первая отправка локальной ветки main и настройка связи с origin/main
git push -u origin main

# Последующие отправки локальных коммитов в связанную удалённую ветку
git push

# Получить изменения и интегрировать их в текущую ветку
git pull

# Просмотреть ветки
git branch

# Создать ветку тnew
git branch new

# Переключиться на ветку
git checkout new

# Слияние веток
git merge new

# Безопасно удалить локальную ветку (Git проверяет, что она слита)
git branch -d new

# Принудительно удалить локальную ветку, даже если изменения не были слиты
git branch -D new2

# Создать локальную копию удалённого репозитория
git clone https://github.com/Stanislav/javarush.git