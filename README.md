# SWYNEX Task 3 - Containerized Delivery Pipeline Demo

## Overview
This project demonstrates a Python CSV validation application running inside a Docker container.

## Dataset
The synthetic dataset contains 24 records and five fields:
- run_id
- stage
- status
- duration_seconds
- version

Original files are preserved in inputs/original/.
Working files are stored in working/.

## Technologies
- Python 3.12
- Docker
- Ubuntu 24.04 WSL

## Build
docker build -t delivery-pipeline-demo:v1 .

## Run
docker run --rm delivery-pipeline-demo:v1

## Environment Configuration
docker run --rm --env-file .env.example delivery-pipeline-demo:v1

## Test Missing Status
docker run --rm delivery-pipeline-demo:v1 python pipeline.py working/synthetic/missing-status.csv

## Test Negative Duration
docker run --rm delivery-pipeline-demo:v1 python pipeline.py working/synthetic/negative-duration.csv

## Security
The container runs as a non-root user named appuser.
No credentials or personal information are included.

## Test Results
- Normal input: PASS
- Missing status detection: PASS
- Negative duration rejection: PASS
- Non-root user verification: PASS
- Environment configuration: PASS

Detailed evidence is stored in evidence/.

## Documentation
- docs/assumptions.md
- docs/decisions.md
- docs/workflow-diagram.md

## Limitations
This is an educational local demonstration using synthetic data. It is not intended for production deployment.
