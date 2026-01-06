import os.path
from google import genai
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        if not os.path.isdir(target_dir):
            return f"Error: \"{directory}\" is not a directory"
        valid_target = (os.path.commonpath([abs_path, target_dir]) == abs_path)
        if not valid_target:
            return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"

        contents = ""
        for item in os.listdir(target_dir):
            abs_item = os.path.join(target_dir, item)
            file_size = os.path.getsize(abs_item)
            is_dir = os.path.isdir(abs_item)
            file_string = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
            contents = contents + file_string

        print(contents)
        return contents

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)