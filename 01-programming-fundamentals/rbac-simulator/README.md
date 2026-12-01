# Role-Based Access Control Simulator

**Version:** 0.1.0  
**Development date:** December 1, 2026  
**Language:** Python  
**Focus:** Identity and Access Management (IAM)

## Overview

I developed this project as the next step in my Python programming progression. It expands on my Authentication Simulator by introducing multiple user accounts and role-based access decisions. The program simulates a corporate access portal where employees, managers, and administrators have different permissions.

## Features

- Three predefined user accounts with case-sensitive credentials
- Three-attempt authentication limit and simulated session lockout
- Role assignment following successful authentication
- Resource directory with role-based authorization
- Invalid menu selection handling and session logout

## Permission matrix

| Resource | Employee | Manager | Administrator |
|---|---|---|---|
| Personal profile | Granted | Granted | Granted |
| Financial records | Denied | Granted | Granted |
| Employee records | Denied | Granted | Granted |
| User permission management | Denied | Denied | Granted (simulation only) |
| System settings | Denied | Denied | Granted |

This exercise illustrates the principle of least privilege: access is restricted according to the authenticated user's assigned role.

## Demonstration

[Launch the browser demo](https://fatimt0829-afk.github.io/python-development-portfolio/rbac/)

The demo executes the original Python script using Pyodide. The browser interface and project documentation were prepared with AI assistance, separately from my Python logic. Use only the fictional credentials listed below.

### Run locally

From this project directory:

```bash
python rbac_simulator.py
```

| Role | Username | Password |
|---|---|---|
| Employee | `employee01` | `employee` |
| Manager | `manager01` | `manager` |
| Administrator | `admin01` | `admin` |

## Technical concepts

Variables, counters, conditional statements, Boolean operators, while loops, string comparisons, input validation, and program state.

## Development reflection

Compared with my first authentication project, this simulator required me to manage separate authentication and authorization loops. I practiced initializing role state before login, grouping Boolean conditions, avoiding infinite loops, and comparing user input against the correct data type. I developed the Python logic independently with debugging feedback; AI assisted with polishing terminal messages, testing, documentation, and publishing.

## Validation

The published Python script passed 28 local test scenarios, including all 15 role/resource combinations, valid logins and logout, invalid credentials, three-attempt lockout, successful login on the final attempt, invalid menu inputs, and multiple resource requests in a session.

## Limitations

This is an educational simulation, not a production access control system. Credentials are hardcoded and intentionally fictional; local Python password input is visible; account lockout lasts only for the current run; displayed records are fictional; permission modification is not implemented. No actual company systems, records, or accounts are accessed.

## Future development

- Replace repeated conditions with reusable functions and structured account data as those concepts are learned.
- Explore secure password handling.
- Add simulated access audit logging.
- Expand permission management.

## Version history

**0.1.0 — December 1, 2026:** Initial multi-user authentication and role-based access simulation.
