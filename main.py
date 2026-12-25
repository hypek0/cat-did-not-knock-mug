# Validate and copy the entry PNG to the output directory.
import os
import shutil


def main():
    script_directory = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_directory, "entry.png")

    with open(source_path, "rb") as source_file:
        image_bytes = source_file.read()

    assert image_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    assert 1 <= len(image_bytes) <= 1048576

    output_directory = "/output"
    os.makedirs(output_directory, exist_ok=True)
    destination_path = os.path.join(output_directory, "entry.png")

    with open(destination_path, "wb") as destination_file:
        destination_file.write(image_bytes)

    os.chmod(destination_path, 0o644)


if __name__ == "__main__":
    main()
