# File Integrity Checker

A Python command-line tool that detects whether a file has been modified. It saves a keyed fingerprint (HMAC-SHA256) of a file, then recomputes it later and compares the two.

## How it works

1. **Save:** the tool reads the file in 4 KB chunks, computes an HMAC-SHA256 using a secret key you type in, and stores the result in `hashes.json`.
2. **Check:** it recomputes the HMAC and compares it with the stored value.
3. **Result:** the file is reported as valid, invalid (modified), missing, or not saved yet.

### Why HMAC instead of a plain hash?

Anyone can calculate a normal SHA-256 hash. If an attacker edits a file, they could also edit the stored hash to match. An HMAC mixes in a secret key, so without the key they cannot produce a matching value.

## Features

- Reads files in chunks, so large files do not fill memory
- Stores hashes for multiple files in one JSON database
- Uses the full file path as the key, so files with the same name in different folders do not clash
- Secret key is entered with `getpass` (hidden) and is never stored
- Handles a missing file, a missing database and an unsaved file

## Requirements

- Python 3.8 or newer
- No external libraries (uses `hashlib`, `hmac`, `json`, `pathlib`, `getpass`)

## Usage

```
python hash.py
```

You will be asked for:

1. **File name:** a file in the same folder as the script, or a relative path such as `sub/test.txt`
2. **save or check**
3. **Secret key:** use the same key for saving and checking

Example:

```
File name: test.txt
Type save or check: save
Secret key:
Saved hash for test.txt
```

Later:

```
File name: test.txt
Type save or check: check
Secret key:
Hash is valid.
```

If the file was changed, or the wrong secret is entered, the result is `Hash is invalid.`

## Project files

| File | Purpose |
|---|---|
| `hash.py` | The program |
| `hashes.json` | Generated database of saved hashes (not uploaded) |

## Limitations

- **The secret protects against edited hashes, not an edited script.** Someone who can change `hash.py` could make it record your secret or skip the check.
- **A lost secret cannot be recovered.** It is not stored anywhere, so you would have to save all files again.
- **Entries can be deleted.** An attacker who can edit `hashes.json` cannot forge a valid hash, but could remove an entry or restore an older file with its older entry.
- **It shows that a file changed, not what changed.**
- **It does not prevent changes**, it only detects them.
- Hashes are checked when you run the tool; it does not watch files continuously.

## Possible improvements

- Scan and verify a whole folder at once
- Show what changed in text files using `difflib`
- Use a timing-safe comparison (`hmac.compare_digest`)
- Reject an empty secret key
- Run checks on a schedule and send alerts

## What I learned

- A hash is a fixed-length fingerprint: the same input always gives the same output, and a tiny change gives a completely different one.
- Hashing is not encryption, because it cannot be reversed.
- SHA-256 is preferred over MD5 and SHA-1 for security.
- Why a plain hash is not enough when the stored hash can be edited, and how HMAC addresses this.
- Reading files in binary mode and in chunks.
- Storing and updating data in JSON without overwriting earlier entries.

## Security notes

- Never commit `hashes.json` or your secret key to GitHub.
- Use a long secret key that is hard to guess.
- This is a learning project, not a replacement for professional integrity tools such as AIDE or Tripwire.
