# Log Report TB2 Harbor Task Fix

This repository contains the corrected implementation of the **Log Report** TB2 Harbor task completed as part of the Handshake assessment.

## Overview

The task processes an Apache-style access log and generates a JSON summary report at:

```text
/app/report.json
```

The generated report contains:

- Total number of requests
- Number of unique client IP addresses
- Most frequently requested path

---

## Issues Fixed

### Task Format

- Updated `task.toml` to comply with the latest TB2 specification.
- Changed `artifacts` from a string to a TOML array.
- Added all required task, metadata, agent, verifier, and environment sections.
- Ensured four-way consistency between the task configuration, instructions, verifier, and solution.

### Instructions

- Rewrote `instruction.md` using the required TB2 prompt format.
- Specified the exact output location (`/app/report.json`).
- Added numbered and unambiguous success criteria.
- Removed ambiguity and aligned the instructions with the verifier.

### Verifier

- Updated `tests/test_outputs.py` to validate the actual JSON values instead of only checking file existence.
- Added comments/docstrings mapping each test to its corresponding instruction success criterion.
- Updated `tests/test.sh` to:
  - Run plain `pytest`
  - Generate `reward.txt`
  - Generate `ctrf.json`
  - Avoid installing dependencies during verification

### Environment

- Replaced the unpinned Docker base image with an approved SHA256-pinned base image.
- Removed the leaked reference solution (`solution_hint.py`) from the build context.
- Installed required verifier dependencies inside the Docker image.

---

## Validation

The task was successfully validated using Harbor.

### Oracle Agent

```text
Reward: 1.0
Trials: 1
Exceptions: 0
```

### NOP Agent

```text
Reward: 0.0
Trials: 1
Exceptions: 0
```

These results confirm that the verifier correctly distinguishes a valid solution from an incorrect solution.

---

## Repository Structure

```text
.
├── task.toml
├── instruction.md
├── README.md
├── environment
│   ├── Dockerfile
│   └── access.log
├── solution
│   ├── solve.py
│   └── solve.toml
└── tests
    ├── test_outputs.py
    └── test.sh
```

---

## Technologies Used

- Harbor (TB2)
- Python 3.13
- Docker
- Pytest
- pytest-json-ctrf

---

## Notes

- The reference solution (`solution_hint.py`) was removed from the build context to prevent leaking the oracle solution.
- The Docker image now uses an approved SHA256-pinned base image.
- The verifier validates the correctness of the generated JSON report rather than only checking file existence.
- The task successfully passes the Oracle agent (Reward = 1) and correctly fails the NOP agent (Reward = 0).

---

## Assessment

This repository was created solely for the Handshake TB2 Harbor assessment.
