This repository is to hold projects created for SDEV 245. 

The first project is a Role-Based Access Control example to show the hard-coded admin and user permissions check.

CIA stands for Confidentiality, Integrity, and Availability. Confidentiality protects information from unauthorized access. Integrity protects information from unautorized changes. Availability ensures authorized users can access information and systems when needed.

Because Bob has the role of a regular user, preventing him from accessing administrative functions helps maintain
confidentiality by restricting access to information and resources above his authorization level.

The second project is a symmetric and asymmetric encryption demonstration using Python. The program uses AES-GCM for symmetric encryption and RSA for asymmetric encryption. Both methods encrypt and decrypt the same plaintext message to demonstrate how each
algorithm works.
AES-GCM uses a single secret key for both the encryption and decryption processes. RSA uses a public key to encrypt the message and a private key to decrypt it. It also verifies the decrypted message matches the original message. For educational purposes,
the program can display the encryption keys when SHOW_KEYS is set to True.
AES is faster and can handle large amounts of data, whereas RSA is slower, and meant to handle smaller amounts of data. The RSA encryption solves the problem of needing to share a single secret key.

The third project consists of three Python files: one demonstrates SHA-256 hashing of text and files, another demonstrates encryption and decryption using a simple Caesar cipher, and the third demonstrates creating and verifying digital signatures using RSA.

## Project 4 - Secure Message Encryption and Integrity Verification

This project demonstrates symmetric encryption and integrity
verification using Python. The program accepts a message from
the user, generates a SHA-256 hash of the message, encrypts
and decrypts the message using AES-GCM, and verifies the
integrity of the message by comparing the original and
decrypted message hashes.

### Confidentiality, Integrity, and Availability

Confidentiality: To prevent unauthorized persons from reading the message, the program encrypts the message using AES-GCM with a randomly generated 256-bit secret key.

Integrity: To verify that the message has not been altered during the encryption and decryption process, the program compares the hash of the original message to the hash of the decrypted message to make sure that they match.

Availability: The original message is available to authorized users through decryption using the correct secret key and nonce. However, the program does not implement permanent storage or backups to ensure long-term availability.

### Entropy and Key Generation

The program uses two sources of cryptographically secure randomness, the 256-bit secret key and the nonce. By having the secret key randomly generated, it makes it more difficult to hack because it's not stagnate and sitting there, waiting to be discovered.The high entropy of the randomly generated key makes it resistant to guessing and brute-force attacks. Additionally, the program generates a random 12-byte nonce using os.urandom(). Using a different nonce for each encryption ensures that identical messages encrypted with the same secret key produce different ciphertext. This helps prevent security vulnerabilities associated with nonce reuse.  
