import os
import json
import logging
import argparse
from typing import List, Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def aggregate_packages(repo_root: str, output_dir: str):
    """
    Scans the repository root for JSON files and aggregates them into database files.
    Expected structure: repo_root/branch/repo/arch/*.json
    """
    if not os.path.exists(repo_root):
        logging.error(f"Input directory '{repo_root}' does not exist.")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        logging.info(f"Created output directory '{output_dir}'")

    # Dictionary to store contents for each (branch, repo, arch) combination
    # Key: (branch, repo, arch), Value: List of package dicts
    databases: Dict[tuple, List[Dict[str, Any]]] = {}

    for root, dirs, files in os.walk(repo_root):
        json_files = [f for f in files if f.endswith('.json')]
        if not json_files:
            continue

        # Try to extract branch, repo, arch from path
        # Assuming path structure: repo_root/branch/repo/arch
        relative_path = os.path.relpath(root, repo_root)
        parts = relative_path.split(os.sep)

        if len(parts) != 3:
            logging.warning(f"Skipping directory with unexpected depth: {root} (parts: {parts})")
            continue

        branch, repo, arch = parts
        db_key = (branch, repo, arch)

        if db_key not in databases:
            databases[db_key] = []

        for file in json_files:
            file_path = os.path.join(root, file)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = json.load(f)
                    databases[db_key].append(content)
            except Exception as e:
                logging.error(f"Error reading {file_path}: {e}")

    # Write aggregated databases to files
    for (branch, repo, arch), contents in databases.items():
        db_filename = f"{branch}_{repo}_{arch}.json"
        db_path = os.path.join(output_dir, db_filename)

        try:
            with open(db_path, 'w', encoding='utf-8') as f:
                json.dump(contents, f, indent=2)
            logging.info(f"Updated {len(contents)} packages in {db_filename}")
        except Exception as e:
            logging.error(f"Error writing database {db_path}: {e}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Aggregate package JSON files into databases.')
    parser.add_argument('--input', default='repo', help='Directory containing the package JSON files (default: repo)')
    parser.add_argument('--output', default='db', help='Directory to save the aggregated database files (default: db)')

    args = parser.parse_args()

    aggregate_packages(args.input, args.output)
