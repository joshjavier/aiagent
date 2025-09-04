from functions.get_files_info import get_files_info


def main():
    args = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
    ]

    for entry in args:
        working_directory, directory = entry
        if directory == ".":
            print("Result for current directory:")
        else:
            print(f"Result for {directory} directory:")
        print(get_files_info(working_directory, directory))


if __name__ == "__main__":
    main()
