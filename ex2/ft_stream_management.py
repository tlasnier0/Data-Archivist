import sys


def main() -> None:
    if len(sys.argv) < 2:
        sys.stdout.write("Usage: ft_archive_creation.py <file>\n")
        return
    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    try:
        sys.stdout.write(f"Accessing file '{sys.argv[1]}'\n")
        file = open(sys.argv[1], "r")
        sys.stdout.write("---\n\n")
        content: str = file.read(-1)
        sys.stdout.write(content + "\n")
        sys.stdout.write("---\n")
        file.close()
        sys.stdout.write(f"File '{sys.argv[1]}' closed.\n\n")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}\n")
        return

    sys.stdout.write(f"Transform data:\n---\n\n"
                     f"{content.replace("\n", "#\n")}\n---\n")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    file_name: str = sys.stdin.readline().rstrip("\n")
    if not file_name:
        sys.stdout.write("Not saving data.\n")
        return
    try:
        sys.stdout.write(f"Saving data to '{file_name}'\n")
        new_file = open(file_name, "w")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error creating file '{file_name}': {e}\n")
        return
    new_file.write(content.replace("\n", "#\n"))
    new_file.close()
    sys.stdout.write(f"Data saved in file '{file_name}'\n")


if __name__ == "__main__":
    main()
