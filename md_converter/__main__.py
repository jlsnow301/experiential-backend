#!/usr/bin/env python3
"""
Converts SEC HTML files to markdown or HTML format.

Usage:
    python3 md_converter.py [--html] [--prune]

Arguments:
    --html: Output as HTML instead of markdown
    --prune: Remove local .htm filings after processing
"""

import argparse
import os
import sys
from pathlib import Path

from common.contants import env
from common.log import log_error, log_success, log_warn
from common.path_utils import get_ticker
from md_converter.start import clean_sec_html


# System layer
def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description="Convert SEC HTML files to markdown or HTML format"
    )
    parser.add_argument(
        "--html", action="store_true", help="Output as HTML instead of markdown"
    )
    parser.add_argument(
        "--prune",
        action="store_true",
        help="Remove filings after processing",
    )
    args = parser.parse_args()

    # Determine file extension based on argument
    output_extension = ".html" if args.html else ".md"

    convert_limit = env["CONVERT_LIMIT"]
    processing_dir = Path(env["PROCESSING_DIR"])
    output_dir = Path(env["OUTPUT_DIR"])

    # Create output directory if it doesn't exist
    output_dir.mkdir(exist_ok=True)

    # Get all HTML files from processing directory
    html_files = list(processing_dir.glob("*.htm"))

    if not html_files:
        log_warn("No .htm files found in the processing directory")
        sys.exit(1)

    completed = 0
    failed = 0
    for input_file in html_files[: int(convert_limit)]:
        output_file = output_dir / f"{input_file.stem}{output_extension}"
        ticker = get_ticker(input_file)

        try:
            clean_sec_html(input_file, output_file, output_extension)

            print(f"Successfully converted {ticker}")
            completed += 1
        except Exception as e:
            failed += 1
            print(f"Error processing {ticker}: {e}")

        if args.prune:
            print(f"Cleaning up {ticker} .htm filing")
            os.remove(input_file)

    log_success(f"Successfully processed {completed} files")
    if failed > 0:
        log_error(f"Failed to process {failed} files")


if __name__ == "__main__":
    main()
