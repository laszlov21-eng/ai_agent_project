from functions.write_file import write_file

tests = [
    ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    ("calculator", "/tmp/temp.txt", "this should not be allowed"),
]

for directory,file,content in tests:
    result = write_file(directory,file,content)
    if isinstance(result, list):
        for line in result:
            print(line)
    else:
        print(result)