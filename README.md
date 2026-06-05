# md2html — Markdown to HTML Converter CLI

A simple, fast CLI tool to convert Markdown files to HTML using the [`markdown`](https://python-markdown.github.io/) library.

## Features

- **File input/output** — convert `.md` → `.html` in one command
- **stdin/stdout mode** — pipe-friendly, works in shell pipelines
- **Markdown extensions** — `tables`, `fenced_code`, `codehilite`, etc.
- **Zero-config** — single file, just install and run

## Install

```bash
pip install .
```

Or just run it directly after installing the dependency:

```bash
pip install markdown
python md2html.py input.md -o output.html
```

## Usage

```
usage: md2html [-h] [-o OUTPUT] [-e [EXTENSIONS ...]] [--version] [input]

Convert Markdown files to HTML.

positional arguments:
  input                 Input Markdown file (omit or use '-' for stdin)

options:
  -h, --help            show this help message and exit
  -o, --output OUTPUT   Output HTML file (omit for stdout)
  -e, --extensions [EXTENSIONS ...]
                        Markdown extensions to enable (e.g. tables fenced_code codehilite)
  --version             show program's version number and exit
```

## Examples

```bash
# File → File
md2html README.md -o README.html

# File → stdout
md2html README.md

# stdin → File
echo "# Hello" | md2html -o hello.html

# stdin → stdout (pipeline)
cat README.md | md2html

# With extensions
md2html README.md -o README.html -e tables fenced_code codehilite
```
