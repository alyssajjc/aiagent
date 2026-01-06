import os.path
from google import genai
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_path = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.isdir(target):
            return (f"Error: Cannot write to \"{file_path}\" as it is a directory")
        valid_target = (os.path.commonpath([abs_path, target]) == abs_path)
        if not valid_target:
            return f"Error: Cannot write to \"{file_path}\" as it is outside the permitted working directory"

        os.makedirs(os.path.dirname(target), exist_ok=True)
        opened_file = open(file_path, mode="w")
        opened_file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the data in content to a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String content to write into the specified file"
            )
        },
    ),
)