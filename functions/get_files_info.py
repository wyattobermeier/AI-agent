from google.genai import types
import os
def get_files_info(working_directory, directory="."):
	abspath = os.path.abspath(working_directory)
	target_dir = os.path.normpath(os.path.join(abspath, directory))
	valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
	if valid_target_dir == False:
		return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
	if os.path.isdir(target_dir) == False:
		return f'Error: "{directory}" is not a directory'
	try:
		string = ""
		for i in os.listdir(target_dir):
			full_path = os.path.join(target_dir, i)
			string += "- " + i + ": file_size=" + str(os.path.getsize(full_path)) + " bytes, is_dir=" + str(os.path.isdir(os.path.abspath(full_path))) + "\n"
	except Exception as e:
		return f'Error: {e}'
	return string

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
