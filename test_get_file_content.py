from config import MAX_CHARS
from functions.get_file_content import get_file_content


def test():
    result = get_file_content("calculator", "lorem.txt")
    print(f"{result}\n")

    result = get_file_content("calculator", "main.py")
    print(f"{result}\n")

    result = get_file_content("calculator", "pkg/calculator.py")
    print(f"{result}\n")

    result = get_file_content(
        "calculator", "/bin/cat"
    )  # (this should return an error string)
    print(f"{result}\n")

    result = get_file_content(
        "calculator", "pkg/does_not_exist.py"
    )  # (this should return an error string)
    print(f"{result}\n")

if __name__ == "__main__":
    test()
