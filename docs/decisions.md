# Implementation Decisions and Limitations

## Decisions

- Used Python 3.12 slim as the Docker base image.
- Created a dedicated non-root user named appuser.
- Used environment variables for runtime configuration.
- Kept the original CSV files separate from working files.
- Preserved the supplied field names and units.
- Rejected missing values and negative durations.
- Saved test output in the evidence directory.

## Limitations

- This is a local demonstration project.
- It does not use cloud infrastructure or production services.
- It does not include orchestration such as Kubernetes.
- It does not connect to external databases or APIs.
- The synthetic dataset is intended only for practice.
