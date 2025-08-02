from config import MAX_CHARS
import os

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