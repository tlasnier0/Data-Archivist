def secure_archive(file_dir: str,
                   action: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "r":
            with open(file_dir, "r") as f:
                file_content = f.read()
                return (True, file_content)
        if action == "w":
            with open(file_dir, "w") as f:
                f.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, "Invalid action argument, "
                    "usage: 'r' -> read, 'w' -> write.")
    except OSError as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:\n" +
          str(secure_archive("/not/existent/file", "r")), end="\n\n")

    print("Using 'secure_archive' to read from an inaccessible file:\n" +
          str(secure_archive("/etc/master.passwd", "r")), end="\n\n")

    content = secure_archive("test_input.txt", "r")
    print("Using 'secure_archive' to read from a regular file:\n" +
          str(content), end="\n\n")

    print("Using 'secure_archive' to write previous content to a new file:\n" +
          str(secure_archive("test_output.txt", "w", content[1])), end="\n\n")


if __name__ == "__main__":
    main()
