import os

def get_files_info(working_directory, directory="."):

    abs_working = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    
    try:
        result = ""
        for item in os.listdir(abs_working):
            item_path = os.path.join(abs_working, item)
            is_dir = os.path.isdir(item_path)
            item_size = os.path.getsize(item_path)
            print_line = f"- {item}: file_size={item_size} bytes, is_dir={is_dir}"
            result += "\n" + print_line
        
        return result
    except Exception as e:
        return f"Error listing files: {e}"


if __name__ == "__main__":
    result = get_files_info("calculator", "pkg")
    print(result)