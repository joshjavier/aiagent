# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
from functions.write_file import write_file


def main():
    args = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    for entry in args:
        working_directory, file_path, content = entry
        print(f"Result for {file_path}:")
        print(write_file(working_directory, file_path, content))


if __name__ == "__main__":
    main()
