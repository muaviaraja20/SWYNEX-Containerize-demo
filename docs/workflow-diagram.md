# Containerized Validation Workflow

## Workflow

1. Original supplied CSV files are preserved in inputs/original/.
2. The working CSV copy is stored in working/.
3. Docker builds an image containing the Python validator and working files.
4. The container runs using the non-root appuser.
5. The Python validator checks required columns, missing values, and duration constraints.
6. Test outputs are saved in the evidence directory.
7. The validation report records expected and observed results.

## Flow

Original CSV Files
        |
        v
Working CSV Copy
        |
        v
Docker Image Build
        |
        v
Non-root Container
        |
        v
Python CSV Validator
        |
        v
Validation Results
        |
        v
Evidence and Report
