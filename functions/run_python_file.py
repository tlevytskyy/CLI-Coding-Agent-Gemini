
import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file (.py) specified by the file_path argument relative to the working directory with the provided args, returns the result of the operation",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the python script (.py), relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="File path to the python script (.py), relative to the working directory",
                
            ),  
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):

    try:
        #check that the filepath is within the active directory
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path,file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if file_path[len(file_path) - 3::] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]

        if args != None:
            command.extend(args)

        process = subprocess.run(command,capture_output=True,text=True,timeout=30,cwd=working_directory)

        output_string = ""

        if process.returncode != 0:
            output_string += f"Process exited with code {process.returncode}\n"

        if process.stdout == None and process.stderr == None:
            output_string += f"No output produced"
        else:
            output_string += f"STDOUT: {process.stdout}STDERR: {process.stderr}"

        return output_string
    
    except Exception as e:
        f"Error: executing Python file: {e}"
        
