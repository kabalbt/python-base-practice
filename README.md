# 🏦 CLI Banking System (Python) 

A simple console-based banking application built in Python to reinforce basic syntax.

## Features

1. Account Creation: Generates a unique 16-digit card number and validates user input(non-empty fields, 4-digit PIN).
2. Authentication & lookup: Securely verifies user credentials (card number + PIN) before accessing sensitive data.
3. Balance management: Supports depositing funds with strict input validation (ensuring positive numeric values).
4. Transaction History: Automatically logs every account creation and financial transaction with updated balances.

## Python Concepts Practiced

Through building this project, I practiced and mastered the following foundational Python topics:
1. Data structures: working with lists of dictionaries ('accounts', 'histories') to store, search, and update structured records in memory.
2. Functions & modularity: Breaking down business logic into reusable helper functions ('find_account', 'add_history') with default arguments ('pin = None') and tuple returns ('(bool, message)').
3. Control Flow & Recursion: Using 'if/elif/else' statements, 'for' loops for searching records, and recursion to guarantee unique card number generation.
4. String manipulation & Validation: Formatting output with f-strings, generating random stings via 'random.choices()', and validating numeric inputs('replace()', 'isdigit()', 'Len()').

## What was Easy and Challenging ?!

**what was easy ?!**
Writing basic conditional logic, formatting f-strings for user output, and appending new records to lists.

**What was challenging ?!**
1. Designing clean validation checks to handle edge cases (such as negative amounts, non-numeric inputs, or missing fields) without crashing the program.
2. Structuring functions so they return consistent status flags alongside user-friendly error messages.
3. Keeping account balances and transaction logs synchronised across different operations.
