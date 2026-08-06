FROM python:3.13-slim

LABEL maintainer="Alexander Pashuk"
LABEL description="Secure Sharing: App to share sensitive information through one-time links"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /opt/app

# Install requirements first so this layer stays cached across code changes
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY . .

# Run as an unprivileged user
RUN useradd --create-home --shell /usr/sbin/nologin app \
 && chown -R app:app /opt/app
USER app

EXPOSE 8000

CMD ["gunicorn", "--config", "gunicorn.conf.py"]
