# import os
# import sys
# from pathlib import Path

# # Handle imports for both direct execution and package imports
# try:
#     from ..config import MAX_CHARS
# except ImportError:
#     sys.path.insert(0, str(Path(__file__).parent.parent))
#     from config import MAX_CHARS


from functions.write_file import write_file


def test() -> None:
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"{result}'\n")

    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"{result}'\n")

    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"{result}'\n")


if __name__ == "__main__":
    test()
