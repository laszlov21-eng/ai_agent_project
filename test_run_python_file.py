from functions.run_python_file import run_python_file

tests = [
    ("calculator", "main.py", None),
    ("calculator", "main.py", ["3 + 5"]),
    ("calculator", "tests.py", None),
    ("calculator", "../main.py", None),
    ("calculator", "nonexistent.py", None),
    ("calculator", "lorem.txt", None),
]

for directory, file, args in tests:
    result = run_python_file(directory, file, args)
    print(result)