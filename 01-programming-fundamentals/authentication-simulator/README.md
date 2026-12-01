# Authentication Simulator

**Version:** 1.0.0  
**Development Date:** December 1, 2026  
**Language:** Python

## Overview

A command-line authentication simulator designed to demonstrate fundamental access control mechanisms, credential validation, and account lockout logic.

I developed this project independently as part of my progression in Python programming, emphasizing the application of foundational concepts to cybersecurity-related scenarios.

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
