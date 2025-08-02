import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python script file in the specified directory, constrained to the working directory.",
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

def run_python_file(working_directory, file_path, args=[]):
    try:
        path = os.path.join(working_directory, file_path)
        abspath = os.path.abspath(path)
        absworking_directory = os.path.abspath(working_directory)

        if not abspath.startswith(absworking_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abspath):
            return f'Error: File "{file_path}" not found.'
        
        if not abspath.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        arg_list = ["python3"] + [file_path] + args

        run_result = subprocess.run(arg_list, capture_output=True, timeout=30, cwd=absworking_directory, text=True, check=False)
        result_list = []
        result_list.append(f"STDOUT: {run_result.stdout}")
        result_list.append(f"STDERR: {run_result.stderr}")
        if run_result.returncode != 0:
            result_list.append(f'Process exited with code {run_result.returncode}')
        if run_result.stdout.strip() == '' and run_result.stderr.strip() == '':
            return 'No output produced'
        
        return '\n'.join(result_list)
        


    except Exception as e:
        return f"Error: executing Python file: {e}"