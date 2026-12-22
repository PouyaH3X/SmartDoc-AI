
import argparse
from pathlib import Path


class Parser:

    def __init__(self) -> None:
        self.parser = argparse.ArgumentParser(
            prog="smartdoc",
            description="SmartDoc AI command-line interface."
        )

        self.parser.add_argument(
            "--version",
            action="version",
            version="%(prog)s 0.1.0"
        )

    def build_parser(self) -> argparse.ArgumentParser:

        subparsers = self.parser.add_subparsers(
            dest="command",
            required=True
        )

        # Analyze command
        analyze_parser = subparsers.add_parser(
            "analyze",
            help="Analyze a document."
        )

        analyze_parser.add_argument(
            "document",
            type=Path,
            help="Path to document."
        )

        analyze_parser.add_argument(
            "-o",
            "--output",
            type=Path,
            default=Path("data/processed"),
            help="Directory to save results."
        )

        analyze_parser.add_argument(
            "-f",
            "--format",
            type=str,
            choices=["json", "txt"],
            default="json",
            help="Output format."
        )

        analyze_parser.add_argument(
            "-l",
            "--language",
            type=str,
            choices=["en", "fa"],
            default="en",
            help="Language for analysis output."
        )

        analyze_parser.add_argument(
            "-v",
            "--verbose",
            action="store_true",
            help="Enable verbose mode."
        )

        analyze_parser.add_argument(
            "--force",
            action="store_true",
            help="Force document processing."
        )

        # Documents command
        documents_parser = subparsers.add_parser(
            "documents",
            help="Manage documents."
        )

        documents_subparsers = documents_parser.add_subparsers(
            dest="documents_command",
            required=True
        )

        documents_subparsers.add_parser(
            "list",
            help="List all documents."
        )

        return self.parser

    def handle_analyze(self, args: argparse.Namespace) -> None:

        # Document validation

        if not args.document.exists():
            self.parser.error(
                f"Document does not exist: {args.document}"
            )

        if not args.document.is_file():
            self.parser.error(
                f"Not a file: {args.document}"
            )

        allowed_extensions = {".pdf", ".txt"}

        if args.document.suffix.lower() not in allowed_extensions:
            self.parser.error(
                "Unsupported document format."
            )

        # Output directory validation

        if args.output.exists() and not args.output.is_dir():
            self.parser.error(
                "Output path must be a directory."
            )

        # Display input information

        print("\nWelcome to SmartDoc AI!\n")

        print(f"Command: {args.command}")
        print(f"Document: {args.document.resolve()}")
        print(f"Output directory: {args.output}")
        print(f"Format: {args.format}")
        print(f"Language: {args.language}")
        print(f"Verbose: {args.verbose}")
        print(f"Force: {args.force}")

        print("\nInput validation: PASSED")

    def handle_documents(self, args: argparse.Namespace) -> None:

        if args.documents_command == "list":
            print("Document list command selected.")


def main() -> None:

    cli = Parser()

    argument_parser = cli.build_parser()

    args = argument_parser.parse_args()

    if args.command == "analyze":
        cli.handle_analyze(args)

    elif args.command == "documents":
        cli.handle_documents(args)


if __name__ == "__main__":
    main()
