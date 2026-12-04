import sys


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        file = open(sys.argv[1], "r")
        print("---\n")
        content = file.read(-1)
        print(content)
        print("---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.\n")
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return

    print(f"Transform data:\n---\n\n{content.replace("\n", "#\n")}\n---")
    file_name: str = input("Enter new file name (or empty): ")
    if not file_name:
        print("Not saving data.")
        return
    try:
        print(f"Saving data to '{file_name}'")
        new_file = open(file_name, "w")
    except OSError as e:
        print(f"Error creating file '{file_name}': {e}")
        return
    new_file.write(content.replace("\n", "#\n"))
    new_file.close()
    print(f"Data saved in file '{file_name}'")


if __name__ == "__main__":
    main()
