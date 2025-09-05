import os

from google.genai import types

from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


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


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)
