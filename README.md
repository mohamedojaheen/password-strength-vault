# Password Strength Vault

**A command-line tool that rates passwords, checks them against a breach list and stores them encrypted.**

[![Tests](https://github.com/mohamedojaheen/password-strength-vault/actions/workflows/ci.yml/badge.svg)](https://github.com/mohamedojaheen/password-strength-vault/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![cryptography](https://img.shields.io/badge/cryptography-4B8BBE?) ![CLI](https://img.shields.io/badge/CLI-222222?logo=gnubash&logoColor=white)

## Features

| Command | What it does |
|---|---|
| `new` | Generate a password (using `secrets`) or enter one, rate it, optionally store it |
| `analyze` | Length, character mix, common patterns, breach list and entropy |
| `retrieve` | Decrypt stored passwords with the master password |
| `check-age` | Flag passwords older than 90 days |

Three wrong master passwords lock retrieval for one minute.

## How storage works

Passwords are encrypted with Fernet (AES-128 with an integrity check), using a key derived from the master password with SHA-256. The breach list holds SHA-1 hashes.

## Run it

```bash
cd Password_Analyzer
pip install -r requirements.txt
python cli.py analyze
```

## Limitations

A learning project, not a replacement for a password manager:

- A single SHA-256 is fast to brute-force. A real vault would use Argon2 or scrypt with a salt.
- The lockout lives in the data file, so anyone holding that file can bypass it.
- The bundled breach list is a tiny sample.
