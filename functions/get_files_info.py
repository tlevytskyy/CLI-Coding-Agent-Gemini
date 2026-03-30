import os
from functions.utils import ValidateFilePermission
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):

    try:

        if not os.path.isdir(directory):
            f'Error: "{directory}" is not a directory'

        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path,directory))
        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{target_file}" as it is outside the permitted working directory'
        
        file_info = ""
        for item in os.listdir(target_file):
            full_path = os.path.join(target_file,item)
            file_info += f"{item}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}\n"
        return file_info
    except Exception as e:
        return f"Error: {e}"
    
