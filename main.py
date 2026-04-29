#!/usr/bin/env python3
"""
Duplicate Finder

Scans a directory and finds duplicate files based on SHA-256 hash.
"""

import os
import argparse
import hashlib
from collections import defaultdict


def hash_file(path, block_size=65536):
    sha = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(block_size), b''):
            sha.update(chunk)
    return sha.hexdigest()


def find_duplicates(directory):
    hashes = defaultdict(list)
    for root, _, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                file_hash = hash_file(file_path)
                hashes[file_hash].append(file_path)
            except IOError:
                # Skip unreadable files
                continue
    duplicates = {hash_value: paths for hash_value, paths in hashes.items() if len(paths) > 1}
    return duplicates


def main():
    parser = argparse.ArgumentParser(description="Find duplicate files in a directory.")
    parser.add_argument('directory', help="Directory to scan for duplicate files.")
    args = parser.parse_args()
    duplicates = find_duplicates(args.directory)
    if not duplicates:
        print("No duplicate files found.")
    else:
        print("Duplicate files found:")
        for hash_value, paths in duplicates.items():
            print(f"Hash: {hash_value}")
            for path in paths:
                print(f"  {path}")
            print()


if __name__ == '__main__':
    main()
