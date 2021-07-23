FROM tiangolo/uvicorn-gunicorn:python3.8


COPY . /app

WORKDIR /app
RUN pip install --no-cache-dir -r requirements.txt

ENV APP_MODULE="app:app"
