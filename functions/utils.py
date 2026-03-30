
import os


def ValidateFilePermission(workingDir, target_path):
    
    abs_path = os.path.abspath(workingDir)
    target_file = os.path.normpath(os.path.join(abs_path,target_path))
    valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path

    return valid_target_dir