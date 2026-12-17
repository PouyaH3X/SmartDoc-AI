import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="SmartDoc AI ClI interfacce.")
    parser.add_argument(
        "document",
        metavar="Document",
        type=Path,
        help="Enter a path to one file."
    )

    args = parser.parse_args()
    document_path: Path = args.document
    if not document_path.exists():
        parser.error(f"File can not be found : {document_path}")
    if not document_path.is_file():
        parser.error(f"Path is not a file : {document_path}")

    print("Welcome to SmartDoc AI!")
    print(f"Selected document : {document_path}")
