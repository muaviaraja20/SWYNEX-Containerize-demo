FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV INPUT_FILE=working/practice-data-working.csv

WORKDIR /app

RUN groupadd --system appgroup && \
    useradd --system --gid appgroup --create-home appuser

COPY --chown=appuser:appgroup pipeline.py /app/pipeline.py
COPY --chown=appuser:appgroup working/ /app/working/

USER appuser

CMD ["python", "pipeline.py"]
