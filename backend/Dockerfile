FROM python:3.15.3-alpine
LABEL authors="christian montoya"

WORKDIR /app/usr/src
COPY requirements.txt .
COPY . .

RUN pip install -r requirements.txt

CMD ["flask", "--app", "run", "run", "--host=0.0.0.0", "--debug"]
