import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
     # Replace to handle calling from within functions dir
    abs_working = os.path.abspath(working_directory).replace("/functions", "")
    target_file = os.path.abspath(os.path.join(working_directory, file_path)).replace("/functions", "")

    if not target_file.startswith(abs_working):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    cmd = ["python", target_file]
    if args:
        cmd.extend(args)

    try:
        completed_process = subprocess.run(
            cmd, 
            timeout=30, 
            cwd=abs_working, 
            capture_output=True,
            text=True  
        )

        if completed_process.returncode != 0:
            return f'Process exited with code {completed_process.returncode}'
        if completed_process.stdout != '':
            return f'STDOUT: \n{completed_process.stdout}'
        if completed_process.stderr != '':
            return f'STDERR: \n{completed_process.stderr}'
        return 'No output produced.'
    
    except Exception as e:
        return f"Error: executing Python file: {e}"


