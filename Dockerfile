FROM python:3.9-slim

# Create a non-root secure user
RUN useradd -m -r appuser

WORKDIR /app

COPY . /app

# Install dependencies and change ownership to the non-root user
RUN pip install --no-cache-dir -r requirements.txt && \
    chown -R appuser:appuser /app

# Switch to the non-root user
USER appuser

CMD ["python", "run.py", "--input", "data.csv", "--config", "config.yaml", "--output", "metrics.json", "--log-file", "run.log"]
