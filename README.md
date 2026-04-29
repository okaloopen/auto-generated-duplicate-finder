# Auto Generated Duplicate Finder

This repository contains a Python script that scans a directory and identifies duplicate files by comparing file contents using SHA-256 hashes. It helps you reclaim disk space by locating redundant copies of files.

## Features

- Recursively scans subdirectories for files.
- Uses SHA-256 hashing to compare file contents.
- Reports groups of duplicate files, listing their paths.
- Uses only Python standard library (no external dependencies).

## Installation

1. Clone this repository or download the `main.py` file.

## Usage

```
python main.py [-h] directory
```

Specify the path to the directory you want to scan. For example:

```
python main.py /path/to/your/folder
```

If duplicate files are found, they will be listed group by group.

## Contributing

Contributions are welcome! Feel free to open issues or pull requests.

## License

This project is licensed under the MIT License.
