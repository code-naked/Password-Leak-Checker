import hashlib
import requests

while True:
    password = input("Enter password (or type 'exit' to quit): ")

    if password.lower() == "exit":
        print("Exiting...")
        break

    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    resp = requests.get(url)

    if resp.status_code != 200:
        print("Error contacting API. Try again later.")
        continue

    hashes = resp.text
    if suffix in hashes:
        print("⚠️  Password LEAKED in data breaches!")
    else:
        print("✅  Password SAFE")
