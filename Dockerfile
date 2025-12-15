FROM python:3.12-slim AS builder
 
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt
 
FROM python:3.12-slim
 
# Create non-root user
RUN useradd -r -u 10001 appuser
 
WORKDIR /app
 
COPY --from=builder /install /usr/local
COPY app.py .
 
# Drop root privileges
USER appuser
 
EXPOSE 8080
 
CMD ["python", "app.py"]