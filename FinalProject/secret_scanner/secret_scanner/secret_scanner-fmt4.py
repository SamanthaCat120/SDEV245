import argparse
import re
import logging
from pathlib import Path

# A basic static security scanner that scans for secrets in files
secret_patterns = {
    "API Key": re.compile(r'(?i)api[_-]?key\s*=\s*[\'"]?[a-zA-Z0-9]{32,}[\'"]?'),
    "Password": re.compile(r'(?i)\bpassword\s*=\s*([\'"])[^\'"\r\n]+\1'),
    "Secret": re.compile(r'(?i)\bsecret\s*=\s*([\'"])[^\'"\r\n]+\1'),
    "AWS Access Key ID": re.compile(r'(?i)aws[_-]?access[_-]?key[_-]?id\s*=\s*[\'"]?[A-Z0-9]{20}[\'"]?'),
    "JSON Web Token": re.compile(r'eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}'),
    "Google API Key": re.compile(r'AIza[0-9A-Za-z-_]{35}'),
    "Google OAuth Client Secret": re.compile(r'GOCSPX-[A-Za-z0-9_-]{28}'),
    "Private Key": re.compile(r'-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----'),

}

def main():
    print("Secret Scanner")
    # configure logging to display messages to the console
    logging.basicConfig(
        level=logging.INFO,
        format='%(levelname)s: %(message)s'
    )
    # Accept path using argparse

    parser = argparse.ArgumentParser(description='Scan files for secrets.')
    parser.add_argument('path', type=str, help='Path to file or directory to scan')
    args = parser.parse_args()
    path = Path(args.path)


    # validate file or directory path.  If it's a directory, recursively scan all files in the directory. If it's a file, scan the file.

    if not path.exists():
        logging.error(f"The specified path does not exist: {path}")
        return
    elif path.is_dir():
        files_to_scan = [file for file in path.rglob('*') if file.is_file()]
    elif path.is_file():
        files_to_scan = [path]
    else:
        logging.error(f"The specified path is neither a file nor a directory: {path}")
        return

    total_files_scanned = 0
    total_secrets_found = 0

    # Compare the contents of the file(s) against a dictionary of regex patterns that match common secrets (e.g., API keys, passwords, etc.)
    for file_path in files_to_scan:
        try:
            logging.info(f"Scanning file: {file_path}")
            with open(file_path, 'r', encoding='utf-8') as file:
                for line_number, line in enumerate(file, start=1):
                    for secret_type, pattern in secret_patterns.items():
    # Record and report any matches found, including the file name and line number where the secret was found. 
                        for match in pattern.finditer(line):
                            total_secrets_found += 1
                            print(f"Secret type: {secret_type}")
                            print(f"File: {file_path}")
                            print(f"Line: {line_number}")
                            print(f"Match: {match.group(0)}")
            total_files_scanned += 1
        except (OSError, UnicodeDecodeError) as e:
            logging.error(f"Error reading file {file_path}: {e}")
    
    # Display scanning summary at the end, including the total number of files scanned and the total number of secrets found.
    logging.info(f"Scanning complete. Total files scanned: {total_files_scanned}. Total secrets found: {total_secrets_found}.")

if __name__ == "__main__":
    main()






