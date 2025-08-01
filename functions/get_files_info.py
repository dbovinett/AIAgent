def get_files_info(working_directory, directory="."):
    import os
    try:
        path = os.path.join(working_directory, directory)
        abspath = os.path.abspath(path)
        absworking_directory = os.path.abspath(working_directory)
        dir_name = ""
        #if directory == ".":
        #    dir_name = "current"
        #else:
        #    dir_name = "'" + directory + "'"
    except Exception as e:
        return f'Error: {str(e)}'

    # Check if path is in the working directory
    try:
        if not abspath.startswith(absworking_directory):
            #print("\nabspath didn't start with directory\n")
            #print(f"abspath: {abspath}\nabsworking_directory: {absworking_directory}\n")
            return (f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory")
        
        # Check if the directory is a directory
        if not os.path.isdir(abspath):
            #print("\npath is not a directory\n")
            return (f'Error: "{directory}" is not a directory')
    except Exception as e:
        return f'Error: {str(e)}'
    
    # List files in the directory
    try:
        files = os.listdir(path)
        file_list = []
        dir_list = []
        for file in files:
            if file.startswith('.') or file == ".":
                continue
            if file.startswith('__'):
                continue
            file_path = os.path.join(path, file)
            size = os.path.getsize(file_path)
            is_directory = os.path.isdir(file_path)
            if not is_directory:
                file_list.append(f"{file}: file_size={size} bytes, is_dir={is_directory}")
            elif is_directory:
                dir_list.append(f"{file}: file_size={size} bytes, is_dir={is_directory}")
        file_list.sort()
        dir_list.sort()
        result_list = []
        for file in file_list:
            result_list.append(f"- {file}")
        for dir in dir_list:
            result_list.append(f"- {dir}")
        #print(f"sorted list \n{file_list}")
        file_result = "\n".join(result_list)
        #print(file_result)
        return file_result
    except Exception as e:
        return f'Error: {str(e)}'
    