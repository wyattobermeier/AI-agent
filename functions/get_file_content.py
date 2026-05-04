from google.genai import types
import os
def get_file_content(working_directory, file_path):
	abspath = os.path.abspath(working_directory)
	target_file = os.path.normpath(os.path.join(abspath, file_path))
	valid_target_file = os.path.commonpath([abspath, target_file]) == abspath
	if valid_target_file == False:
		return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
	if os.path.isfile(target_file) == False:
		return f'Error: File not found or is not a regular file: "{file_path}"'
	with open(target_file, "r") as f:
		file_content_string = f.read(10000)
		if f.read(1):
			file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
	return file_content_string

schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description="Reads the contents of the specified file (limit 10000 characters)",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
                	type=types.Type.STRING,
                	description="File path to read, relative to the working directory (default is the working directory itself)",
			),
		},
		required=["file_path"]
	),
)
