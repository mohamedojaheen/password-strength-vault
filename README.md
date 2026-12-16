# Password Strength Vault

**A command-line tool that generates and rates passwords, checks them against a breach list and stores them encrypted.**

[![Tests](https://github.com/mohamedojaheen/password-strength-vault/actions/workflows/ci.yml/badge.svg)](https://github.com/mohamedojaheen/password-strength-vault/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![cryptography](https://img.shields.io/badge/cryptography-4B8BBE) ![CLI](https://img.shields.io/badge/CLI-222222?logo=gnubash&logoColor=white)

## Commands

| Command | What it does |
|---|---|
| `python cli.py new` | Generate a password (or type one), rate it and optionally store it |
| `python cli.py analyze` | Full report on a password, without storing it |
| `python cli.py retrieve` | Decrypt stored passwords with the master password |
| `python cli.py check-age` | Flag entries older than 90 days |
| `python cli.py -help` | Help |

## How a password is rated

| Check | Passes when |
|---|---|
| Length | at least 12 characters |
| Complexity | upper case, lower case, digit and symbol all present |
| Common patterns | does not contain `123456`, `password` or `qwerty` |
| Breach list | its SHA-1 hash is not in the list |
| Entropy | at least 50 bits, computed as `length × log2(character set)` |

Each failed check produces a specific suggestion.

## How storage works

```mermaid
flowchart LR
    M[Master password] -- scrypt + salt --> K[Key]
    P[Password] --> F[Fernet encrypt]
    K --> F
    F --> J[(passwords.json<br/>ciphertext, salt, time)]
```

- Generated passwords use Python's `secrets` module and are copied to the clipboard.
- The key comes from **scrypt** (n = 2¹⁴, r = 8) with a random 16-byte salt for every entry.
- Fernet is AES-128-CBC with an HMAC, so tampering is detected.
- Entries written by earlier versions still open.
- The master password is never echoed to the screen.
- Three wrong master passwords lock retrieval for 60 seconds.

## Setup

```bash
git clone https://github.com/mohamedojaheen/password-strength-vault.git
cd password-strength-vault/Password_Analyzer
pip install -r requirements.txt
python cli.py analyze
```

Run it from that folder, since the breach list and vault are read from the current directory.

## Tests

```bash
python -m unittest -v
```

Eight tests cover breach detection, strong passwords, odd input, the encrypt/decrypt round trip, unique salts, older entries, no plain text on disk and wrong master passwords.

## Files

| File | Role |
|---|---|
| `cli.py` | Commands and prompts |
| `analyzer.py` | Checks and feedback |
| `utils.py` | Entropy |
| `storage.py` | Encryption, lockout, ageing |
| `breached_passwords.txt` | Sample breach hashes |

## Security limitations

A learning project, not a replacement for a password manager:

- The lockout is stored in the vault file, so anyone holding the file can remove it. scrypt is what slows offline guessing.
- The breach list is tiny; a real tool would query a k-anonymity service such as Have I Been Pwned.
