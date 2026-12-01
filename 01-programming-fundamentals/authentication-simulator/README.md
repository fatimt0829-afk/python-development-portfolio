# Authentication Simulator

**Version:** 1.0.0  
**Development Date:** December 1, 2026  
**Language:** Python

## Overview

I developed this project independently as part of my progression in Python programming. It is a command-line authentication simulator that demonstrates basic credential validation and access control.

Version 0.1 introduces username and password verification, failed login attempt tracking, and a simulated account lockout after three unsuccessful authentication attempts. As I develop my Python skills, I plan to expand the program with additional security features and improve its implementation.

## Features
- Username and password validation
- Case-sensitive authentication
- Failed login attempt tracking
- Remaining attempt notifications
- Simulated account lockout after three unsuccessful attempts
- Authentication success and security alert messages

## Technical Concepts

- Variables and counters
- Conditional statements
- Boolean operators
- While loops
- User input processing
- Program control flow

## Interactive Demo

[Launch browser demo](https://fatimt0829-afk.github.io/python-development-portfolio/) 

The demo runs the original v1.0.0 Python source using Pyodide in the browser. No Python installation is required. The browser interface was created with AI assistance and is separate from my independently developed Python implementation. Use only the fictional credentials below.

## Execution

Run the program using:

`python authentication.py`

### Demonstration Credentials
- Username: `admin`
- Password: `Secure123`

These are fictional credentials intended exclusively for demonstration and testing.

## Development Reflection

During the initial development, I encountered challenges involving conditional nesting, the sequencing of authentication checks, and the placement of the failed-attempt counter.

Through debugging and feedback, I restructured the program to validate both credentials simultaneously and enforce the authentication attempt limit correctly.

## Current Limitations

This project is an educational simulation, not a production authentication system. Credentials are hardcoded, password input is visible, and account lockout does not persist after the program terminates.

## Future Development

- [x] Basic authentication and attempt limiting
- [ ] Multi-user authentication
- [ ] Password hashing
- [ ] Authentication event logging
- [ ] Suspicious activity detection

## Version History

**V1.0.0 — December 1, 2026**

Initial implementation of credential validation, failed-attempt tracking, and simulated account lockout.
