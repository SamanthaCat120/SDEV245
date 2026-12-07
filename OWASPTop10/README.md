# OWASP Top 10 Vulnerability Analysis and Remediation

## Example 1 - Broken Access Control (JavaScript)

### Security Flaw
The program retrieves a user from the database based on the ID supplied in the URL. The code is problematic for a few reasons. It doesn't verify that the person is logged in, so an unauthenticated user could access sensitive information. The person could also change the ID in the URL and access information about a user that they don't have authorization to view. In addition, detailed error messages could reveal sensitive information that an attacker could use to exploit the application.
### Corrected Code
```javascript
//make sure user is authenticated
app.get('/profile/:userId', (req, res) => {

    // Make sure user is authenticated
    if (!req.user) {
        return res.status(401).send('Unauthorized');
    }

    // Make sure user is authorized to access the requested resource
    if (req.user.id !== req.params.userId) {
        return res.status(403).send('Access denied');
    }

    User.findById(req.params.userId, (err, user) => {
        if (err) return res.status(500).send('Internal server error');
        if (!user) return res.status(404).send('User not found');
        res.json(user);
    });
});
```
### Explanation of Security Improvements
By adding if statements, the code now checks to make sure the user is authenticated and authorized to access the requested material. Additionally, the error message is a generic error message to prevent sensitive information about the application from being exposed.

### OWASP References
https://top10.owasp.org/2025/A01_2025-Broken_Access_Control
https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html

## Example 2 - Broken Access Control (Python)
### Security Flaw
Like the above example, the code does not verify whether the person accessing the information is authenticated and authorized to do so. The code snippet shows the application retrieving account information using the `user_id` supplied in the URL without checking whether the account belongs to the person making the request. This is an example of Insecure Direct Object Reference (IDOR), a type of Broken Access Control. By changing the `user_id`, an attacker could access information from other accounts.
### Corrected Code
```python
from flask import jsonify
from flask_login import current_user

@app.route('/account/<int:user_id>')
def get_account(user_id):
    # Make sure user is authenticated
    if not current_user.is_authenticated:
        return jsonify({'error': 'Unauthorized access'}), 401

    # Validate the user ID
    if user_id <= 0:
        return jsonify({'error': 'Invalid user ID'}), 400

    # Make sure user is authorized to access the requested resource
    if current_user.id != user_id:
        return jsonify({'error': 'Forbidden access'}), 403

    # Retrieve the user from the database
    user = db.query(User).filter_by(id=user_id).first()

    # Make sure the user exists
    if user is None:
        return jsonify({'error': 'User not found'}), 404

    return jsonify(user.to_dict())
```
### Explanation of Security Improvements
The code now checks that the user is authenticated and verifies that the user is authorized to access the information. This code posed the same problems as the first example. The four issues that were addressed were preventing unauthenticated users from accessing information, authorization to prevent users from accessing information they do not have permission to view, error handling to prevent sensitive internal application details from being exposed, and the code also handles situations where the account doesn’t exist.

### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html

## Example 3 – Cryptographic Failure (Java)
### Security Flaw
The main security flaw with this code is that it hashed using MD5, an outdated hashing program that is not suitable for storing passwords according to OWASP, and it did not salt the passwords before hashing. Therefore, the passwords could be more easily cracked. MD5 is a fast hashing program and allows hackers to test large numbers of password guesses quickly. 
### Corrected Code
```java
import java.security.SecureRandom;
import java.security.NoSuchAlgorithmException;

public String hashPassword(String password) throws NoSuchAlgorithmException {
    // Generate a random salt

    byte[] salt = new byte[16];
    SecureRandom sr = new SecureRandom();
    sr.nextBytes(salt);
    
    // Use a strong hashing algorithm with a high number of iterations
    int iterations = 600000;
    int keyLength = 256;

    // Use PBKDF2 with HMAC SHA-256 for hashing the password

    PBEKeySpec spec = new PBEKeySpec(password.toCharArray(), salt, iterations, keyLength);

    // Get the instance of the SecretKeyFactory for PBKDF2 with HMAC SHA-256

    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHMACSHA256");

    // Generate the password hash

    byte[] hash = skf.generateSecret(spec).getEncoded();

    // Clear the password from the specification

    spec.clearPassword();

    // Encode the salt and hash for storage
    String encodedSalt = Base64.getEncoder().encodeToString(salt);
    String encodedHash = Base64.getEncoder().encodeToString(hash);

    // Return the iterations, encoded salt and hash concatenated for storage
    return iterations + ":" + encodedSalt + ":" + encodedHash;
}
```
### Explanation of Security Improvements
The code snippet was corrected by hashing passwords using PBKDF2 with HMAC-SHA256. A randomly generated salt was added to ensure that the password hashes would be different for each user, even if they used the same password. Additionally, using 600,000 iterations increases the computational effort required to crack passwords.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
## Example 4 – Cryptographic Failure (Python)
### Security Flaw
The original code snippet uses SHA-1, an outdated hashing algorithm that is unsuitable for secure password storage. The code didn’t salt the passwords so passwords that were the same would also be the same hash. This would make a rainbow table attack easier. SHA-1 requires very little computational effort, so that it would allow someone to test large numbers of passwords quickly. This is not ideal. 

### Corrected Code
```python
from argon2 import PasswordHasher
from argon2.low_level import Type

def hash_password(password):
    # Use a secure hashing algorithm, Argon2id
    ph = PasswordHasher(
        time_cost=2,  # Number of iterations
        memory_cost=19456,  # Memory cost in kibibytes (19 MiB)
        parallelism=1,  # Degree of parallelism
        hash_len=32,  # Length of the hash
        salt_len=16,  # Length of the salt
        type=Type.ID  # specify Argon2id
    )
    return ph.hash(password)
```
### Explanation of Security Improvements
Changed the code to use Argon2id, the password hashing algorithm recommended by OWASP. The memory cost was set to 19 MiB, with two iterations, a parallelism of one, a 32-byte hash, and a 16-byte randomly generated salt. The memory cost and iterations increase the computational resources required to crack passwords, while the random salt helps protect against rainbow table attacks and makes it extremely unlikely that users with identical passwords would having identical password hashes. Basically, this makes large-scale password cracking attacks more resource-intensive.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
## Example 5 – SQL Injection (Java)
### Security Flaw
This code is vulnerable to SQL injection because the Java directly concatenates user input into an SQL query. This means that an attacker could add additional SQL code that could cause harm or reveal more of the database than what the person is authorized to see. The code does not separate user-supplied data from SQL commands.
### Corrected Code
```java
import java.sql.PreparedStatement;
import java.sql.ResultSet;

// Use a prepared statement to prevent SQL injection

String username = request.getParameter("username");
String query = "SELECT * FROM users WHERE username = ?";
PreparedStatement pstmt = connection.prepareStatement(query);
pstmt.setString(1, username);
ResultSet rs = pstmt.executeQuery();
```
### Explanation of Security Improvements
Changed the code to use a prepared statement to prevent SQL injection. This separates the user-supplied data from the SQL commands rather than directly concatenating it into the query. The `setString()` method is used to bind the username to the ? placeholder. This is known as query parameterization. The user input is treated as data rather than executable SQL code, even if the input contains SQL syntax. 
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
## Example 6 – NoSQL Injection (JavaScript)
### Security Flaw
As the comment in this code points out, directly trusting query parameters can lead to NoSQL injection. The code directly trusts user-supplied query parameters, even when they could contain MongoDB query operators that manipulate the behavior of the database query. It does not validate that the supplied username is a string, so an attacker could potentially retrieve unauthorized information.
### Corrected Code
```javascript
// Use allowlist input validation to prevent NoSQL injection

const Joi = require('joi');

app.get('/user', (req, res) => {
    // Validate query parameters
    const { error, value } = Joi.object({
        username: Joi.string().alphanum().max(30).required()
    }).validate(req.query);

    if (error) {
        return res.status(400).json({ error: error.details[0].message });
    }
    // Query the database using the validated input

    db.collection('users').findOne({ username: value.username }, (err, user) => {

        // check for database errors
        if (err) return res.status(500).json({ error: 'Internal server error' });

        // make sure user exists
        if (!user) return res.status(404).json({ error: 'User not found' });

        res.json(user);
    });
});
```
### Explanation of Security Improvements
The corrected code uses Joi to validate the input parameters. The username is required to be a string of only alphanumeric characters, with a maximum length of 30 characters. These restrictions prevent MongoDB query operators from being accepted and limit excessively long input. The database is then queried using the validated input rather than the original query parameters, and the code checks whether the requested user exists. Error handling was also added to prevent information disclosure by using a generic error message rather than allowing detailed database errors that could reveal information about the database structure. It also helps prevent application crashes.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html
## Example 7 – Insecure Design (Python)
### Security Flaw
The primary security flaw in this code is that simply knowing someone’s email address is sufficient to reset their password. The code does not verify whether the person requesting the password reset is authorized to do so, which could allow an attacker to take over another user’s account. There were also no password strength requirements in the original code, and the new password was stored in plaintext.
### Corrected Code
```python
import hashlib
import hmac
from datetime import datetime, timezone
from flask import request
from argon2 import PasswordHasher

ph = PasswordHasher()

def verify_token(user, token):
    # Check if a reset token exists

    if user.reset_token_hash is None or user.reset_token_expiry is None:
        return False

    # Generate hash of the submitted token

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    # Verify the reset token by comparing its hash with the stored hash
   
    if not hmac.compare_digest(token_hash, user.reset_token_hash):
        return False
    
    # Check if the token has expired
    if user.reset_token_expiry <= datetime.now(timezone.utc):
        return False
    
    return True

@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form.get('email')
    new_password = request.form.get('new_password')
    token = request.form.get('token')
    if not email or not new_password or not token:
        return 'Missing required fields', 400
    user = User.query.filter_by(email=email).first()
    if user is None or not verify_token(user, token):
        return 'Invalid or expired reset token', 400
    if len(new_password) < 15:
        return 'Password must contain at least 15 characters', 400
    user.password = ph.hash(new_password)
    # invalidate the reset token after use
    user.reset_token_hash = None
    user.reset_token_expiry = None
    
    db.session.commit()
    return 'Password reset'
```
### Explanation of Security Improvements
Changed the code so that it included token verification as well as input validation. Added a requirement of a minimum length password of at least 15 characters to encourage a stronger password. Used SHA_256 for token hashing so that the verification was done without storing the original token in plaintext. Used Argon2id to hash the password and securely salt the password before hashing to make hashes unique. Included an expiration check so that expired tokens couldn’t be used. Used the `hmac.compare_digest()` method to help protect against timing attacks. Mandated generic error messages to help prevent attackers from discovering registered email addresses. Also, the token is invalidated after use so that a token could not be re-used after it was already used to reset a password once.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
## Example 8 – Software and Data Integrity Failures (HTML)
### Security Flaw
The primary security flaw is that the original code loads and executes an external JavaScript file without verifying that its contents have not been altered. If an attacker compromised the external server and modified the JavaScript file, the browser could unknowingly execute malicious code. This could allow an attacker to steal sensitive information or manipulate the webpage.
### Corrected Code
```html
# Use a Subresource Integrity (SRI) hash to ensure the integrity of the external script
<script src="https://cdn.example.com/lib.js" integrity="sha384-BASE64_ENCODED_HASH" crossorigin="anonymous"></script>
```
### Explanation of Security Improvements
Incorporated a Subresource Integrity (SRI) hash to make sure the file has not been altered. The code uses SHA-384 which has the browser calculate the hash of the downloaded script and compares it with the expected hash. If the hashes don’t match, the browser blocks the script from executing. Also, `crossorigin=”anonymous”` allows the cross-origin request without sending cross-origin credentials, such as cookies, HTTP authentication credentials or TLS client certificates. A placeholder hash was used in this example. In a working application, the hash would need to be generated from a trusted copy of the external JavaScript file.
### OWASP References
https://owasp.org/Top10/2021/A08_2021-Software_and_Data_Integrity_Failures/
## Example 9 – Server-Side Request Forgery (Python)
### Security Flaw
The original code snippet is vulnerable to Server-Side Request Forgery (SSRF) attacks, where an attacker tricks a server into making requests to resources that the attacker is not authorized to access. The code accepts any URL supplied by the user and processes the request without validating whether the destination is allowed. This could allow an attacker to access internal network resources or retrieve sensitive information.
### Corrected Code
```python
import requests

# Use a whitelist of allowed URLs to prevent SSRF attacks while not allowing redirects

allowed_urls = [
    "https://api.example.com/data",
    "https://api.example.com/users"
]
url = input("Enter URL: ")
if url not in allowed_urls:
    print("Invalid URL")
else:
    try:
        response = requests.get(url, timeout=10, allow_redirects=False)
        response.raise_for_status()
        print(response.text)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
```
### Explanation of Security Improvements
Added a whitelist (or allowlist) of URLs to prevent SSRF attacks and also added code to prevent redirects. If the URL was not in the allowed list of URLs, the program returns with an error message of “Invalid URL” and will not progress any. (Sample URLs were used in this code. Actual URLs would be used in an working program.) By preventing redirects, it prevents an approved URL from redirecting the request to an unauthorized destination and bypassing the allowlist. Incorporated a 10-second timeout to prevent the application waiting indefinitely for connection or response activity. Exception handling was also added to handle failed requests and HTTP errors without crashing the program.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
## Example 10 – Identification and Authentication Failures (Java)
### Security Flaw
The main security flaw with this code is that it stored the password in plaintext. If a hacker gained access to the database, the passwords would be easily readable. The code is a direct string comparison versus using any salting and hashing or other secure password verification method.
### Corrected Code
```java
import org.springframework.security.crypto.argon2.Argon2PasswordEncoder;

Argon2PasswordEncoder encoder =
    new Argon2PasswordEncoder(16, 32, 1, 19456, 2);

if (encoder.matches(inputPassword, user.getPassword())) {
    // Login success
}
```
### Explanation of Security Improvements
Added Spring Security’s Argon2PasswordEncoder to support securely salted and hashed passwords rather than storing passwords in plaintext. If an attacker were to gain access, the passwords would not be immediately readable. Cracking them would take considerably more computational resources. The encoder also handles password verification and salt extraction. The encoder is configured according to OWASP’s recommended minimum Argon2id parameters. The `matches()` method verifies the submitted password against the stored password hash rather than directly comparing plaintext passwords.
### OWASP References
https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

