FROM python:3.11-slim

# avoid create .pyc file, and force to print logs to k8s samitaneously.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# copy the packages list to use the Docker Cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all the code
COPY . .

EXPOSE 50051
