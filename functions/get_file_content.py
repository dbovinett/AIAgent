from config import MAX_CHARS
import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path relative to the working directory. If not provided, writes to the working directory itself.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        path = os.path.join(working_directory, file_path)
        abspath = os.path.abspath(path)
        absworking_directory = os.path.abspath(working_directory)
        if not abspath.startswith(absworking_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abspath):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(abspath, "r") as f:
            file_content_string = f.read()
            if len(file_content_string) > MAX_CHARS:
                with open(abspath, "r") as f:
                    # Read only the first MAX_CHARS characters
                    file_content_string = f"{f.read(MAX_CHARS)}...File \"{file_path}\" truncated at 10000 characters"
            return file_content_string
    except Exception as e:
        return f'Error: {str(e)}'