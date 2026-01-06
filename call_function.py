from calculator.functions import get_files_info, get_file_content, write_file, run_python_file
from google import genai
from google.genai import types

available_functions = types.Tool(
    function_declarations=[get_files_info.schema_get_files_info, get_file_content.schema_get_file_content,
                           write_file.schema_write_file, run_python_file.schema_run_python_file],
)