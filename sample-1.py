import os
import sqlite3
import hashlib
import yaml
import requests  # ❌ Known dependency vulnerability (older versions had RCE issues)
import ssl       # ❌ Using SSL module insecurely
import warnings

from flask import Flask, request

app = Flask(__name__)

# -------------------------
# 6. Import Library Vulnerability Example
# -------------------------

# ❌ Using deprecated / insecure SSL contexts
def insecure_ssl_request(url):
    # Disable cert verification completely — risky!
    warnings.filterwarnings("ignore")
    
    insecure_context = ssl._create_unverified_context()  # ❌ Deprecated + insecure
    return requests.get(url, verify=False)  # ❌ verify=False triggers SAST warnings


# ❌ Import inside try-except hiding dependency errors
try:
    import Crypto   # ❌ PyCrypto is deprecated & insecure (RCE + ECB issues)
except Exception:
    pass  # ❌ Silent failure hides missing or vulnerable dependencies


# -------------------------
# 1. SQL Injection Example
# -------------------------
def get_user(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ Vulnerable: direct string concat allows SQL Injection
    query = f"SELECT * FROM users WHERE id = {user_id};"
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()
    return result


# -------------------------
# 2. Command Injection Example
# -------------------------
def run_ping(host):
    # ❌ Vulnerable: unsanitized input passed to system command
    os.system("ping -c 1 " + host)


# -------------------------
# 3. Weak Hashing Example
# -------------------------
def hash_password(password):
    # ❌ Vulnerable: MD5 is cryptographically weak
    return hashlib.md5(password.encode()).hexdigest()


# -------------------------
# 4. Unsafe YAML Parsing Example
# -------------------------
def load_config(path):
    with open(path, "r") as f:
        # ❌ Vulnerable: yaml.load allows arbitrary code execution
        return yaml.load(f, Loader=yaml.Loader)
        # CodeQL will recommend yaml.safe_load()


# -------------------------
# 5. Web Endpoint for Testing
# -------------------------
@app.route("/test", methods=["GET"])
def test():
    user_id = request.args.get("id", "1")
    host = request.args.get("host", "127.0.0.1")
    pwd = request.args.get("pwd", "admin")
    target_url = request.args.get("url", "https://example.com")

    # Trigger vulnerabilities
    user = get_user(user_id)
    run_ping(host)
    hashed = hash_password(pwd)

    # NEW: trigger insecure SSL + deprecated library issue
    try:
        http_res = insecure_ssl_request(target_url)
        http_data = http_res.text
    except Exception as e:
        http_data = str(e)

    return {
        "user_output": str(user),
        "hashed_pwd": hashed,
        "insecure_http_data": http_data
    }


if __name__ == "__main__":
    app.run(debug=True)
