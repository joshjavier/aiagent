import os


def get_files_info(working_directory, directory="."):
    target_path = os.path.abspath(os.path.join(working_directory, directory))

    if not target_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_path):
        return f'Error: "{directory}" is not a directory'

    files_info = ""
    for entry in os.listdir(target_path):
        entry_path = os.path.join(target_path, entry)
        file_size = f"{os.path.getsize(entry_path)} bytes"
        is_dir = os.path.isdir(entry_path)
        files_info += f" - {entry}: file_size={file_size}, is_dir={is_dir}\n"
    return files_info
