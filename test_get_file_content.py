from functions.get_file_content import get_file_content

tests = [
#    ("lorem.txt","lorem.txt")
    ("main.py", "main.py"),
    ("pkg/calculator.py", "pkg/calculator.py"),
    ("/bin/cat", "/bin/cat"),
    ("pkg/does_not_exist.py", "pkg/does_not_exist.py"),
]

for directory, message in tests:
    result = get_file_content("calculator", directory)
    print(message)
    if isinstance(result, list):
        for line in result:
            print(line)
    else:
        print(result)