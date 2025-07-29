def get_files_info(working_directory, directory="."):
    import os
    path = os.path.join(working_directory, directory)
    
    # Check if path is in the working directory
    if not path.startswith(working_directory):
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    
    # Check if the directory is a directory
    if not os.path.isdir(path):
        return (f'Error: "{directory}" is not a directory')
    
    # List files in the directory
    try:
        files = os.listdir(path)
        file_list = set()
        file_list.add(f"Result for current directory:")
        for file in files:
            file_path = os.path.join(path, file)
            size = os.path.getsize(file_path)
            is_directory = os.path.isdir(file_path)
            file_list.add(f"- {file}: file_size={size} bytes, is_dir={is_directory}")
        return "\n".join(file_list)
    except Exception as e:
        return f'Error: {str(e)}'
    