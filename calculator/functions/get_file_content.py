import os.path
from config import CHAR_LIMIT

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


    except Exception as e:
        return f"Error: {e}"