
FROM python:3.14-slim

WORKDIR /app

COPY sample-app/ .

CMD ["python3", "app.py"]
