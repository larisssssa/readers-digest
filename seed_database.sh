#!/bin/bash

rm db.sqlite3
rm -rf ./digestapi/migrations
pipenv run python manage.py migrate
pipenv run python manage.py makemigrations digestapi
pipenv run python manage.py migrate digestapi
pipenv run python manage.py loaddata users
pipenv run python manage.py loaddata tokens
pipenv run python manage.py loaddata books
pipenv run python manage.py loaddata categories