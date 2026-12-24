import argparse
from pathlib import Path
import sys


from smartdoc_ai.bootstrap import build_ingestion_use_case
from smartdoc_ai.domain.exceptions import SmartDocError
from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)

from smartdoc_ai.bootstrap import (
    build_ingestion_use_case,
    build_document_repository,
)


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

    def handle_analyze(
        self,
        args: argparse.Namespace,
        ingestion: IngestDocument,
    ) -> int:

        try:
            document = ingestion.execute(args.document)

        except (SmartDocError, OSError, ValueError) as error:
            print(
                f"SmartDoc Error: {error}",
                file=sys.stderr
            )
            return 1

        print("\nDocument ingested successfully!")
        print(f"ID: {document.id}")
        print(f"Filename: {document.filename}")
        print(f"Stored at: {document.storage_path}")

        if args.verbose:
            print(f"Source: {document.source_path}")
            print(f"Size: {document.size_bytes} bytes")
            print(f"SHA256: {document.sha256}")

        return 0

    def handle_documents(self, args: argparse.Namespace) -> None:
        if args.documents_command == "list":

            repository = build_document_repository()
            documents = repository.list_all()

            if not documents:
                print("No documents found.")
                return

            print("\nRegistered Documents:\n")

            for document in documents:

                print(f"ID: {document.id}")
                print(f"Filename: {document.filename}")
                print(f"SHA256: {document.sha256}")
                print(f"Stored at: {document.storage_path}")
                print("-" * 50)


def main() -> int:

    cli = Parser()

    argument_parser = cli.build_parser()
    args = argument_parser.parse_args()

    if args.command == "analyze":
        ingestion = build_ingestion_use_case()

        return cli.handle_analyze(
            args=args,
            ingestion=ingestion,
        )
    elif args.command == "documents":
        return cli.handle_documents(args)

    return 0


if __name__ == "__main__":
    main()
