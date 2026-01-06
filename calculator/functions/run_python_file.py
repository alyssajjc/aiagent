import os.path
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_path = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(abs_path, file_path))
        if not os.path.isfile(target):
            return f"Error: \"{file_path}\" does not exist or is not a regular file"
        valid_target = (os.path.commonpath([abs_path, target]) == abs_path)
        if not valid_target:
            return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"
        if not file_path.endswith(".py"):
            return f"Error: \"{file_path}\" is not a Python file"

        command = ["python", target]
        if args != None:
            command.extend(args)
        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory)

        output_string = ""
        if completed_process.returncode != 0:
            output_string +=  f"Process exited with code {completed_process.returncode}"
        if len(completed_process.stderr) == 0 and len(completed_process.stdout) == 0:
            output_string += "No output produced"
        else:
            output_string += f"\nSTDOUT: {completed_process.stdout}"
            output_string += f"\nSTDERR: {completed_process.stderr}"

        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run the python file from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional list of additional args to be passed into the python file upon execution",
                items=types.Schema(
                    type=types.Type.STRING,
                    description = "Single command-line argument",
                )
            )
        },
    ),
)