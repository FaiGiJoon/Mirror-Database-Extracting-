import os
import json
import logging
import argparse
from typing import Dict, Any, List, Optional

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def parse_desc(content: str) -> Dict[str, Any]:
    """
    Parses the content of an Arch Linux .desc file into a dictionary.

    The format consists of %TAG% followed by one or more lines of values.
    """
    data = {}
    current_tag = None

    for line in content.splitlines():
        line = line.strip()
        if not line:
            continue

        if line.startswith('%') and line.endswith('%'):
            current_tag = line[1:-1].lower()
            data[current_tag] = []
        elif current_tag:
            data[current_tag].append(line)

    # Flatten single-item lists to strings (except for known list fields if any)
    # Common Arch Linux tags like DEPENDS, OPTDEPENDS, PROVIDES, REPLACES, CONFLICTS should probably remain lists.
    list_fields = {'depends', 'optdepends', 'provides', 'replaces', 'conflicts', 'makedepends', 'checkdepends'}

    final_data = {}
    for tag, values in data.items():
        if tag in list_fields:
            final_data[tag] = values
        else:
            final_data[tag] = values[0] if len(values) == 1 else values

    return final_data

def convert_file(input_path: str) -> bool:
    """
    Reads a .desc file, parses it, and writes the output to a .json file.
    """
    try:
        if not os.path.exists(input_path):
            logging.error(f"The path '{input_path}' does not exist.")
            return False

        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()

        parsed_data = parse_desc(content)

        output_path = os.path.splitext(input_path)[0] + '.json'

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(parsed_data, f, indent=2)

        logging.info(f"Successfully converted '{input_path}' to '{output_path}'")
        return True

    except Exception as e:
        logging.error(f'Error processing file {input_path}: {e}')
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert Arch Linux .desc files to JSON.')
    parser.add_argument('input_files', nargs='+', help='Path to one or more .desc files.')

    args = parser.parse_args()

    for file_path in args.input_files:
        convert_file(file_path)
