FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose the ADK Web UI port
EXPOSE 8000

# Run ADK Web
CMD ["adk", "web", ".", "--port", "8000", "--host", "0.0.0.0"]
