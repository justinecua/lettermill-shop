FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY kislapProj/requirements.txt .
RUN pip install -r requirements.txt

COPY kislapProj/ .

RUN useradd --system --no-create-home lettermill
USER lettermill

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/api/health/', timeout=4)"

CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn kislapProj.wsgi:application --bind 0.0.0.0:8000 --workers 3 --timeout 60 --access-logfile -"]
