import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    abs_working_directory = os.path.abspath(working_directory)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(
            ["python3", abs_file_path] + args,
            timeout=30,
            capture_output=True,
            cwd=abs_working_directory,
        )

        result = ""
        if completed_process.stdout:
            result += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr:
            result += f"STDERR: {completed_process.stderr}\n"
        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}\n"

        return result if result else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the Python script to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arguments",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        # required=["file_path"],
    ),
)
