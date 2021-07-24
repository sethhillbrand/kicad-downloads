FROM tiangolo/uvicorn-gunicorn:python3.8


COPY . /app

WORKDIR /app
RUN pip install --no-cache-dir -r requirements/production.txt

ENV APP_MODULE="app.main"
ENV PORT=8081

# use a different user as open shift wants non-root containers
# do it at the end here as it'll block our "root" commands to set the container up
USER 1000