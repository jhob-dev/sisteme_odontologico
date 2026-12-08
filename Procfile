web: python manage.py migrate && python manage.py ensure_superuser && python manage.py collectstatic --noinput && gunicorn consultorio_odontologico.wsgi --bind 0.0.0.0:$PORT
