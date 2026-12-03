# Загрузка laba7 на GitHub

Репозиторий `laba7` уже создан. Если работа ведётся локально, из этой папки можно связать её с ним:

```bash
git init
git add .
git commit -m "Лаба 7: первый Python-проект"
git branch -M main
git remote add origin https://github.com/kochbildjon3478/laba7.git
git push -u origin main
```

Для следующих изменений используйте `git add .`, `git commit -m "..."`, `git push`.
Никогда не публикуйте токен GitHub в файлах проекта.
