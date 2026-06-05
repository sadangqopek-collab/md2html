#!/usr/bin/env python3
"""Markdown to HTML Converter CLI tool.

Converts Markdown files to HTML. Supports file input/output and stdin/stdout mode.
"""

import argparse
import sys
import os

import markdown


def main():
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to HTML."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default=None,
        help="Input Markdown file (omit or use '-' for stdin)",
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Output HTML file (omit for stdout)",
    )
    parser.add_argument(
        "-e", "--extensions",
        nargs="*",
        default=None,
        help="Markdown extensions to enable (e.g. tables fenced_code codehilite)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="md2html 1.0.0",
    )

    args = parser.parse_args()

    # ----- Read input -----
    if args.input and args.input != "-":
        if not os.path.isfile(args.input):
            print(f"Error: input file not found: {args.input}", file=sys.stderr)
            sys.exit(1)
        with open(args.input, "r", encoding="utf-8") as f:
            md_text = f.read()
        input_source = args.input
    else:
        md_text = sys.stdin.read()
        input_source = "stdin"

    # ----- Convert -----
    try:
        extensions = args.extensions if args.extensions else []
        html = markdown.markdown(md_text, extensions=extensions)
    except Exception as e:
        print(f"Error: conversion failed: {e}", file=sys.stderr)
        sys.exit(1)

    # ----- Write output -----
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(html)
        if input_source != "stdin":
            print(f"Converted {input_source} → {args.output}")
        else:
            print(f"Converted stdin → {args.output}")
    else:
        sys.stdout.write(html)


if __name__ == "__main__":
    main()
