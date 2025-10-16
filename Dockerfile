FROM python:3.11-slim

WORKDIR /app

# Install system dependencies required by cryptography and other libraries
RUN apt-get update && apt-get install -y build-essential libssl-dev libffi-dev python3-dev

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=8080
CMD ["uvicorn","api.server:app","--host","0.0.0.0","--port","8080"]