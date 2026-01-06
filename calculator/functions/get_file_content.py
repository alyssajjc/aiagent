import os.path
from config import CHAR_LIMIT
from google import genai
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(abs_path, file_path))
        if not os.path.isfile(target):
            return (f"Error: File not found or is not a regular file: \"{file_path}\"")
        valid_target = (os.path.commonpath([abs_path, target]) == abs_path)
        if not valid_target:
            return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"

        opened_file = open(target)
        contents = opened_file.read(CHAR_LIMIT)

        if opened_file.read(1):
            contents += f"[...File \"{file_path}\" truncated at {CHAR_LIMIT} characters]"

        return contents

    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Prints the first 10000 characters of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)