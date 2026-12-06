# Начало работы

## Виртуальное окружение и библиотеки

### Необходимые программы:

- python >= 3.10
- VS Code
- git bash (в linux по умолчанию уже установлен)

<b>Виртуальное окружение</b>
- создать виртуальное окружение (чтобы не засорять установками систему)

все команды приведены для терминала git bash
```bash
$ python venv venv  # Create a virtual environment
$ source venv/Scripts/activate  # Activate the virtual environment
$ pip install pandas  # Install pandas
```

- создать файл 
```bash
touch 01_test.py   # или сразу для ipynotebok - touch 01_test.ipynb