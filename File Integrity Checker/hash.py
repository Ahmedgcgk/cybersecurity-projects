import hashlib
from pathlib import Path
import json
import hmac
from getpass import getpass


def gethash(path,secret):
    h = hmac.new(secret, digestmod=hashlib.sha256)
    with open(path, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            h.update(data)
    return h.hexdigest()

def save(path,secret):
    key = str(path.resolve())
    if not path.is_file():
        print("File not found.")
        return
    hashes = {}
    if DB.exists():
        with open(DB, "r") as f:
            hashes = json.load(f)
    hashes[key] = gethash(path,secret)
    with open(DB, "w") as f:
        json.dump(hashes, f, indent=4)
    print("Saved hash for", path.name)

def check(path,secret):
    key = str(path.resolve())
    if not DB.exists():
        print("No hash database found. Please run save() first.")
        return
    else:
        with open(DB, "r") as f:
            hashes = json.load(f)
        if not path.exists():
            print("File is missing.")
            return
        if key not in hashes:
            print("This file hasn't been saved yet.")
            return
        current_hash = gethash(path,secret)
        if current_hash == hashes.get(key):
            print("Hash is valid.")
        else:
            print("Hash is invalid.")


DB = Path(__file__).parent / "hashes.json"

filename = input("File name: ")
path = Path(__file__).parent / filename

choice = input("Type save or check: ").strip().lower()
secret = getpass("Secret key: ").encode()

if choice == "save":
    save(path,secret)
elif choice == "check":
    check(path,secret)
else:
    print("Please type save or check.")