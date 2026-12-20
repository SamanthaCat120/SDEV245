# Secret Scanner

## Project Overview

This is a basic program to scan a file or folder of files in order to detect potentially hardcoded secrets.

## Features
- Command-line interface using argparse.
- Scans individual files or recursively scans directories.
- Uses regular expressions to detect potentially hardcoded secrets.
- Reports the secret type, filename, line number, and matched string.
- Uses logging to report scanning activity and errors.
- Provides a summary of the total files scanned and secrets found.
- Handles invalid paths and file-reading errors.

## Requirements
- Python 3
- Access to a command-line terminal

The program uses the following Python standard library modules:

- argparse
- re
- logging
- pathlib

No additional packages are required.

## Secret Detection Patterns
The scanner uses regular expressions to identify the following
types of potentially hardcoded secrets:

- **Anthropic API Key** – Identifies Anthropic API key formats.
- **AWS Access Key ID** – Identifies AWS access key identifiers.
- **JSON Web Token (JWT)** – Identifies three-part encoded tokens.
- **Google API Key** – Identifies Google API key formats.
- **Google OAuth Client Secret** – Identifies OAuth client secrets.
- **Private Key** – Identifies PEM private key headers.
- **Password** – Identifies hardcoded password assignments.

All regular expression patterns except the password pattern were obtained from the regextokens repository. The password pattern was suggested by GitHub Copilot in Visual Studio.

## How to Run the Program
This program is designed to be run from the terminal. It requires a command-line argument specifying the path to the file or directory to be scanned.

From the FinalProject directory, use the following commands:

To scan an individual file:

python .\secret_scanner\secret_scanner\secret_scanner.py .\test_files\sample_secrets.txt

To scan an entire directory:

python .\secret_scanner\secret_scanner\secret_scanner.py .\test_files

The program displays any potential secrets found and provides a summary of the total number of files successfully scanned and the total number of matches found.

## Testing and Results
| Test | Expected Result | Status |
| --- | --- | --- |
| Individual file | Detect and report secrets | Passed |
| Directory | Scan multiple files | Passed |
| Individual regex patterns | Detect all seven types of secrets using fabricated credentials | Passed |
| Clean file | Report zero secrets | Passed |
| Invalid path | Display an error message | Passed |

## References

https://github.com/odomojuli/regextokens
