import os,subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_file == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file' 
        command = ["python", target_file]
        if args:
            command.extend(args)
        Completed_Process = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        returncode = Completed_Process.returncode
        output = ""
        if returncode != 0:
            output += f"Process exited with code {returncode}\n"
        if not Completed_Process.stdout and not Completed_Process.stderr:
            output += "No output produced"
        else:
            if Completed_Process.stdout:
                output += f"STDOUT: {Completed_Process.stdout}"
            if Completed_Process.stderr:
                output += f"STDERR: {Completed_Process.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
