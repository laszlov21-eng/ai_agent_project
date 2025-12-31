from functions.get_files_info import get_files_info

tests = [
    (".", "Result for current directory:"),
    ("pkg", "Result for 'pkg' directory:"),
    ("/bin", "Result for '/bin' directory:"),
    ("../", "Result for '../' directory:"),
]

for directory, message in tests:
    result = get_files_info("calculator", directory)
    print(message)
    if isinstance(result, list):
        for line in result:
            print(line)
    else:
        print(result)