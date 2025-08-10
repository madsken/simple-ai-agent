import os
from config import *
def get_file_content(working_directory, file_path):
    # Replace to handle calling from within functions dir
    abs_working = os.path.abspath(working_directory).replace("/functions", "")
    target_file = os.path.abspath(os.path.join(working_directory, file_path)).replace("/functions", "")

    if not target_file.startswith(abs_working):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) == MAX_CHARS:
                file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'