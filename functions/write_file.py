import os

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
