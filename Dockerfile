FROM python:3.11-alpine AS build

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
RUN python manage.py collectstatic --noinput


FROM alpine:3.19

RUN apk add --no-cache python3 py3-pip

WORKDIR /run
COPY --from=build /app /run

EXPOSE 8000

ENTRYPOINT python3 /run/manage.py runserver 0.0.0.0:8000