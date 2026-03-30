import os

from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file in text format. Relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File Path to the desired file content. Relative to the working directory",
            ),
        },
        required=["file_path"]
    ),
)

def get_file_content(working_directory, file_path):
        try:
                
            #check that the filepath is within the active directory

            abs_path = os.path.abspath(working_directory)
            target_file = os.path.normpath(os.path.join(abs_path,file_path))
            valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path

            if not valid_target_dir:
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            
            #Check that the file is indeed a file
            if not os.path.isfile(target_file):
                return f'Error: File not found or is not a regular file: "{target_file}"'
            
            with open(target_file,"r") as file:
                file_content = file.read(MAX_CHARS)

                if file.read(1):
                    file_content += f'[...File "{target_file}" truncated at {MAX_CHARS} characters]'

                return file_content
        except Exception as e:
            return f"Error: {e}"
        



            
        


        
