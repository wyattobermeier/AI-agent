from google.genai import types
import subprocess
import os
def run_python_file(working_directory, file_path, args=None):
	abspath = os.path.abspath(working_directory)
	target_file = os.path.normpath(os.path.join(abspath, file_path))
	valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
	if valid_target_file == False:
		return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
	if os.path.isfile(target_file) == False:
		return f'Error: "{file_path}" does not exist or is not a regular file'
	if not file_path.endswith(".py"):
		return f'Error: "{file_path}" is not a Python file'
	try:
		command = ["python", target_file]
		if not args == None:
			command.extend(args)
		result = subprocess.run(command, capture_output=True, text=True, timeout=30)
		output = ""
		if not result.returncode == 0:
			output += f"Process exited with code {result.returncode}"
		if result.stdout == "" and result.stderr == "":
			output += "No output produced"
		else:
			if not result.stdout == "":
				output += "STDOUT: " + result.stdout
			if not result.stderr == "":
				output += "STDERR: " + result.stderr
		return output
	except Exception as e:
		return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
	description="Executes the specified python file with optional arguments",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The path to the file to run, relative to the working directory",
			),
			"args": types.Schema(
				type=types.Type.ARRAY,
				items=types.Schema(type=types.Type.STRING),
				description="Optional argument(s) to pass on to the function being called",
			),
		},
		required=["file_path"]
	),
)
