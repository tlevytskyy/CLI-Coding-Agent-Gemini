import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content to a file at the provided file path Relative to the working directory. The contents of the file at the file path is overwritten with the content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File Path to the desired file. Relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the desired file.",
            ),
        },
        required=["file_path","content"]
    ),
)


def write_file(working_directory, file_path, content):
    try:
                
        #check that the filepath is within the active directory
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path,file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot write to "{target_file}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{target_file}" as it is a directory'
        
        target_dir = os.path.dirname(target_file)
        if target_dir:
            os.makedirs(target_dir, exist_ok=True)

        with open(target_file,"w") as file:
            file.write(content)

        return f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
        
        
    except Exception as e:
        return f"Error: {e}"