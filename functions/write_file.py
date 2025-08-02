import os
from google.genai import types

schema_write_file= types.FunctionDeclaration(
    name="write_file",
    description="Writes the string to the specified file the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write to, relative to the working directory. If not provided, writes to the working directory itself.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the given file.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        path = os.path.join(working_directory,file_path)
        abs_working_directory = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(path)
       
        dir_list = abs_file_path.split("/")
        dir_only = dir_list[:len(dir_list)-1]
        dir_only_join = "/".join(dir_only)

        if not os.path.exists(dir_only_join):
            os.makedirs(dir_only_join)
            print("Made Directories")
            with open(abs_file_path, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
       
        if not abs_file_path.startswith(abs_working_directory):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
       
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    
    
    
    except Exception as e:
        return f'Error: {str(e)}' 
