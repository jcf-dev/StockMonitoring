FROM python:3.10.0-slim-buster

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1


WORKDIR /src

COPY Pipfile Pipfile
COPY Pipfile.lock Pipfile.lock
RUN pip3 install --upgrade pip
RUN pip3 install pipenv && pipenv install --system