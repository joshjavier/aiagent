# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
# from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    args = [
        ("calculator", "main.py"),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py"),
        ("calculator", "../main.py"),
        ("calculator", "nonexistent.py"),
    ]

    for entry in args:
        if len(entry) == 2:
            working_directory, file_path = entry
            print(f"Result for {file_path}:")
            print(run_python_file(working_directory, file_path))
        if len(entry) == 3:
            working_directory, file_path, args = entry
            print(f"Result for {file_path} with args {args}:")
            print(run_python_file(working_directory, file_path, args))


if __name__ == "__main__":
    main()
