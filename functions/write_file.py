from google.genai import types
import os
def write_file(working_directory, file_path, content):
	abspath = os.path.abspath(working_directory)
	target_file = os.path.normpath(os.path.join(abspath, file_path))
	valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
	if valid_target_file == False:
		return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
	if os.path.isdir(target_file) == True:
		return f'Error: Cannot write to "{file_path}" as it is a directory'
	try:
		os.makedirs(os.path.dirname(target_file), exist_ok=True)
		with open(target_file, "w") as f:
			f.write(content)
	except Exception as e:
		return f'Error: {e}'
	return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
	name="write_file",
	description="writes content to a file, creating the necessary directories for the file, and overwrites the file if it exists",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="the path to the file to write",
			),
			"content": types.Schema(
				type=types.Type.STRING,
				description="the content to write to the file"
			),
		},
		required=["file_path", "content"]
	),
)
