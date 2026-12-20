This repository is to hold projects created for SDEV 245. 

## Project 1 - Role-Based Access Control

The first project shows user and admin access checks using hardcoded logic, to demonstrate Role Based Access Control.

### Confidentiality, Integrity, and Availability
Confidentiality, Integrity and Availability. Confidentiality means users can’t access information they’re not authorized to see. Integrity means users can’t modify information they’re not authorized to change. Availability means users can’t be denied access to information they’re authorized to see.

Since Bob is a user, his restriction to access admin functions helps protect the confidentiality of other users’ information.
The second project uses Python to implement both symmetric and asymmetric encryption. In the symmetric encryption example the message is encrypted and decrypted using the same secret key with the AES-GCM algorithm. In the asymmetric example the message is encrypted with the RSA public key and decrypted with the RSA private key. RSA also includes the functionality to check if the decrypted message is the same as the original message. To help the user understand how these algorithms work encryption keys can be displayed by setting the ‘SHOW_KEYS’ variable to true. Compared to AES, RSA is slow and is more appropriate to be used with short messages. To solve the security issue of sharing a secret key with the other party, RSA can be used to encipher the message with a public key and the recipient can use their private key to decipher the message.

## Project 2 - Symmetric and Asymmetric Encryption

The third project consists of three Python programs. One implements encryption and decryption using Caesar cipher, another implements signature creation and verification using RSA, and the third implements hashing of files and texts using SHA-256.

## Project 3 - Using Python: SHA-256 Hashing, Encryption/Decryption, Verifying Digital Signatures

The program uses AES-GCM with a randomly generated 256 bit secret key to protect the confidentiality of the message.  The program compares the hash of the original message to the hash of the decrypted message to ensure the message was not modified during transmission.

## Project 4 - Secure Message Encryption and Integrity Verification

This project uses symmetric encryption using AESGCM and SHA-256 Hashing. 

### Confidentiality, Integrity, and Availability
Availability of the message is protected as authorized users may access the message at any time, but the message itself is not stored.

To generate the secret key and nonce, the program uses the system’s random number generator. Since the secret key is randomly generated and unique to each session, guessing it would require first discovering the key. Further, brute forcing it would be nearly impossible because of the length and randomness of the key. The nonce, like the secret key, is also randomly generated with each use of the encryption function to increase security.  Each time the function is called, a unique ciphertext is created to encrypt the message. These ensure confidentiality.

Integrity is verified by the comparison of the originally hashed message and the hashing of the decrypted message.

### Entropy and Key Generation

The program creates a random nonce of length 12 bytes using os.urandom(). Use of a different nonce each time the encryption function is called ensures the same message is not encrypted in the same way each time.

## Project 5 - See README file in OWASPTop10 folder
[View OWASP Top 10 Assignment](./OWASPTop10/README.md)

## Final Project
[Secret Scanner](FinalProject/README.md)
