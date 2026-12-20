#import necessary modules
import argparse
import re
import logging
from pathlib import Path

# A basic static security scanner that scans for secrets in files
secret_patterns = {
    "Anthropic API Key": re.compile(r'\bsk-ant-api03-[0-9A-Za-z_-]{93}AA\b'),
    "AWS Access Key ID": re.compile(r'\b(?:A3T[A-Z0-9]|AKIA|ASIA|ABIA|ACCA)[A-Z2-7]{16}\b'),
    "JSON Web Token": re.compile(r'\bey[A-Za-z0-9_-]{10,}\.ey[A-Za-z0-9/_-]{10,}\.[A-Za-z0-9/_-]{10,}'),
    "Google API Key": re.compile(r'\bAIza[0-9A-Za-z_-]{35}\b'),
    "Google OAuth Client Secret": re.compile(r'\bGOCSPX-[A-Za-z0-9_-]{28}\b'),
    "Private Key": re.compile(r'-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY-----'),
    "Password": re.compile(r'(?i)\bpassword\s*=\s*([\'"])[^\'"\r\n]+\1'),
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






