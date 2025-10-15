# tocmaker

`tocmaker` is a tool for importing and exporting pdf bookmarks with a custom format, as well as performing other PDF management tasks.

## Requirements

`tocmaker` utilizes the following command-line tools:
- [PDFtk](https://www.pdflabs.com/tools/pdftk-server/)
- [pdfinfo](https://www.xpdfreader.com/pdfinfo-man.html)
- [pdfjam](https://github.com/rrthomas/pdfjam)

They must be installed and available in your system's `PATH` before running `tocmaker`.

## Installation

You can install `tocmaker` using `pip`:

```shell
$ pip install .
```

## Custom format

This is a simple example of a bookmark file.

```
10 Chapter 1
25 Chapter 2
	26 Section 1
		26 SubSection 1
		27 SubSection 2
	30 Section 2
41 Chapter 3
```

## Usage

`tocmaker` is a command-line tool with several subcommands.

### `create`

Create a new pdf by adding the given bookmarks.

```shell
$ tocmaker create input.pdf -o out.pdf -b bookmark.txt
```

### `override`

Override the bookmarks of the given pdf file.

```shell
$ tocmaker override input.pdf -b bookmark.txt
```

### `export`

Export the bookmarks of the given pdf into a file.

```shell
$ tocmaker export input.pdf -b bookmark.txt
```

### `wrap`

Wrap the bookmarks with the given string.

```shell
$ tocmaker wrap input.pdf -o out.pdf -w "My Document"
```

### `get-date`

Extracts and prints the creation or modification date from a PDF.

```shell
$ tocmaker get-date input.pdf
```

### `resize`

Resizes a PDF to A4 or fits it to A4 while preserving aspect ratio.

```shell
$ tocmaker resize a4 file1.pdf file2.pdf
$ tocmaker resize fit file1.pdf
```
