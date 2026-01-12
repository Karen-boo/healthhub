FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for MariaDB and Healthchecks
RUN apt-get update && apt-get install -y netcat-openbsd default-libmysqlclient-dev build-essential

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Make entrypoint executable
RUN chmod +x entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["./entrypoint.sh"]