import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import hashlib


# Accept a message from the user

message = input("Enter a message to encrypt: ").encode()

# Generate and save the SHA-256 hash of the message 

original_hash = hashlib.sha256(message).hexdigest()
print("Original SHA-256 Hash:", original_hash)

# Generate AESGCM key

secret_key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(secret_key)

# Generate a random nonce

nonce = os.urandom(12)

# Encrypt the message and store results in a variable named ciphertext

ciphertext = aesgcm.encrypt(nonce, message, None)
print("Encrypted message:", ciphertext)

# Decrypt the message+

decrypted_message = aesgcm.decrypt(nonce, ciphertext, None)
print("Decrypted message:", decrypted_message.decode())

# Verify the integrity of the decrypted message by comparing its SHA-256 hash with the original hash

decrypted_message_hash = hashlib.sha256(decrypted_message).hexdigest()
print("Decrypted SHA-256 Hash:", decrypted_message_hash)

if original_hash == decrypted_message_hash:
    print("Integrity verified: The decrypted message matches the original.")
else:
    print("Integrity check failed: The decrypted message may have been tampered with.")