import os

from google.genai import types

from config import MAX_CHARS

# import os
# import sys
# from pathlib import Path

# # Handle imports for both direct execution and package imports
# try:
#     from ..config import MAX_CHARS
# except ImportError:
#     sys.path.insert(0, str(Path(__file__).parent.parent))
#     from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_dir, "r") as file:
            content = file.read(MAX_CHARS)
            if file.read(MAX_CHARS + 1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content

    except Exception as e:
        return f"Error getting file contents: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a file in the working directory, truncated to a maximum number of characters if necessary. The file path should be relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read, relative to the working directory. Must be a regular file and cannot be outside the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

