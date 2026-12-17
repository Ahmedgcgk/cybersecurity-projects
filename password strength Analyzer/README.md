# Password-Strength-Analyzer
a simple password analyzer

## What it checks
- Length
- Character variety
- Repeats and sequences (forwards and backwards)
- Your name in the password
- Common passwords

## How scoring works
Each vulnerability it catches, it deducts points depending on its weight or adds points if the vulnerability passes. 

## How to run
python password.py 

common.txt should be in the file with password.py

## Limitations
- Doesn't catch letter swaps like p@ssw0rd
- Doesn't detect dates
- Doesn't recognise predictable phrases
