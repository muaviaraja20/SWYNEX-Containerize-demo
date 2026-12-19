# Assumptions

1. The supplied CSV files contain synthetic practice data.
2. The original input files must remain unchanged.
3. The working CSV is used for validation.
4. The five required column names must remain unchanged:
   - run_id
   - stage
   - status
   - duration_seconds
   - version
5. run_id is treated as text.
6. duration_seconds must be an integer greater than or equal to zero.
7. Missing or blank required values are rejected, not silently replaced.
8. No real customer data, personal information, or credentials are used.
