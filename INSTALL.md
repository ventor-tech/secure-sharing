# Installation

Installation of SecureSharing is pretty simple.

## Production

1. You may want to modify configuration file. To do this copy `.env.example`
file to `.env` and change parameters if needed. One required parameter
to change is `SECRET_KEY`.

**NOTE** The `.env` file is read by the container at runtime and is never
copied into the image, so changing it only requires a restart, not a rebuild.

2. Build and run Docker containers.

**NOTE** Check [this link](https://docs.docker.com/engine/install/debian/)
to find out how to install Docker on Debian.

```bash
docker compose build && docker compose up -d
```

3. Configure Nginx proxy.

```bash
apt install nginx
cd /etc/nginx/sites-available
nano secure.conf
```

Insert the following configuration:

```
server {
	listen                80;
	server_name           <your_domain_name>;

	location / {
        proxy_pass        http://localhost:8000;
        proxy_set_header  Host              $host;
        proxy_set_header  X-Real-IP         $remote_addr;
        proxy_set_header  X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header  X-Forwarded-Proto $scheme;
    }
}
```

Remove default configuration and enable app:

```
rm /etc/nginx/sites-enabled/default
ln -s /etc/nginx/sites-available/secure.conf /etc/nginx/sites-enabled/
```

4. Generate SSL certificates. We recommend to use LetsEncrypt to generate
valid SSL certificates.

Check [this document](https://certbot.eff.org/instructions?ws=nginx&os=debian)
to find out how to install Certbot for Nginx on Debian.

After installation run the following command to automatically generate
certificates for `<your_domain_name>` specified in Nginx configuration:

```bash
certbot --nginx
```

Certbot will update Nginx configuration to redirect from HTTP to HTTPS automatically.
It will also create cron job to renew certificates automatically before they expired.

5. Now you should be able to open `https://<your_domain_name>` in browser.

## Development

To run development server locally:

```bash
cd <project_dir>
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
gunicorn --config gunicorn.conf.py
```

**NOTE** You need Redis server installed somewhere. For example, run it
locally in Docker:

```bash
docker run -d -p 6379:6379 --name redis redis:8-alpine
```

**NOTE** `requirements.txt` holds the runtime dependencies only.
`requirements-dev.txt` includes those plus the test and lint tooling.

### Run tests

```bash
pytest
```

To see coverage report

```bash
coverage run -m pytest
coverage report
```

### Lint

```bash
ruff check .
```
