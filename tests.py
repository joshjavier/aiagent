# from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


def main():
    args = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    for entry in args:
        working_directory, file_path = entry
        print(f"Result for {file_path}:")
        print(get_file_content(working_directory, file_path))


if __name__ == "__main__":
    main()
