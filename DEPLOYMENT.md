# 🚀 Deployment Guide

This guide covers deploying the Weather Fishing Bot to production.

## Prerequisites

- Python 3.9 or higher
- OpenWeatherMap API key
- Server with domain name (optional but recommended)
- SSL certificate (recommended for production)

## Environment Variables

Create a `.env` file or set these environment variables:

```bash
# Required
WEATHER_API_KEY=your_openweathermap_api_key_here

# Optional
FLASK_ENV=production
PORT=5000
HOST=0.0.0.0
LOG_LEVEL=INFO
SECRET_KEY=your_secret_key_here  # Generate a random key for production
```

## Deployment Options

### Option 1: Using Gunicorn (Recommended for Production)

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Set environment variables:**
```bash
export FLASK_ENV=production
export WEATHER_API_KEY=your_api_key_here
export PORT=5000
```

3. **Run with Gunicorn:**
```bash
gunicorn -c gunicorn_config.py wsgi:app
```

Or with custom settings:
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 --timeout 30 wsgi:app
```

### Option 2: Using systemd (Linux)

1. **Create service file** `/etc/systemd/system/weather-fishing-bot.service`:

```ini
[Unit]
Description=Weather Fishing Bot
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/weather-fishing-bot
Environment="PATH=/path/to/weather-fishing-bot/venv/bin"
Environment="FLASK_ENV=production"
Environment="WEATHER_API_KEY=your_api_key_here"
ExecStart=/path/to/weather-fishing-bot/venv/bin/gunicorn -c gunicorn_config.py wsgi:app
Restart=always

[Install]
WantedBy=multi-user.target
```

2. **Enable and start service:**
```bash
sudo systemctl enable weather-fishing-bot
sudo systemctl start weather-fishing-bot
sudo systemctl status weather-fishing-bot
```

### Option 3: Using Docker

1. **Create Dockerfile:**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_ENV=production
ENV PORT=5000

EXPOSE 5000

CMD ["gunicorn", "-c", "gunicorn_config.py", "wsgi:app"]
```

2. **Build and run:**
```bash
docker build -t weather-fishing-bot .
docker run -d -p 5000:5000 --env-file .env weather-fishing-bot
```

### Option 4: Using Nginx as Reverse Proxy

1. **Install Nginx:**
```bash
sudo apt-get update
sudo apt-get install nginx
```

2. **Create Nginx configuration** `/etc/nginx/sites-available/weather-fishing-bot`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

3. **Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/weather-fishing-bot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

4. **Set up SSL with Let's Encrypt:**
```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

## Platform-Specific Deployment

### Heroku

1. **Create Procfile:**
```
web: gunicorn -c gunicorn_config.py wsgi:app
```

2. **Set environment variables:**
```bash
heroku config:set WEATHER_API_KEY=your_api_key_here
heroku config:set FLASK_ENV=production
```

3. **Deploy:**
```bash
git push heroku main
```

### AWS Elastic Beanstalk

1. **Create `.ebextensions/python.config`:**
```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: wsgi:app
```

2. **Set environment variables in EB console or:**
```bash
eb setenv WEATHER_API_KEY=your_api_key_here FLASK_ENV=production
```

### DigitalOcean App Platform

1. **Create `app.yaml`:**
```yaml
name: weather-fishing-bot
services:
- name: web
  source_dir: /
  github:
    repo: your-username/weather-fishing-bot
    branch: main
  run_command: gunicorn -c gunicorn_config.py wsgi:app
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  envs:
  - key: WEATHER_API_KEY
    value: your_api_key_here
    scope: RUN_TIME
  - key: FLASK_ENV
    value: production
    scope: RUN_TIME
```

### Railway

1. **Set environment variables in Railway dashboard**
2. **Railway will auto-detect and deploy**

## Security Checklist

- [ ] Set `FLASK_ENV=production`
- [ ] Use a strong `SECRET_KEY`
- [ ] Enable HTTPS/SSL
- [ ] Set up firewall rules
- [ ] Keep dependencies updated
- [ ] Use environment variables for sensitive data
- [ ] Enable rate limiting (consider using Flask-Limiter)
- [ ] Set up monitoring and logging
- [ ] Regular backups (if using database)

## Monitoring

### Health Check Endpoint

The app includes a health check endpoint:
```
GET /api/health
```

Use this for monitoring and load balancer health checks.

### Logging

Logs are output to stdout/stderr. In production, configure log aggregation:
- Use a service like Papertrail, Loggly, or CloudWatch
- Or configure systemd journald for systemd services

## Performance Optimization

1. **Worker Configuration:**
   - Adjust `workers` in `gunicorn_config.py` based on CPU cores
   - Formula: `(2 × CPU cores) + 1`

2. **Caching:**
   - Consider adding Redis for caching weather data
   - Cache API responses for 5-10 minutes

3. **CDN:**
   - Serve static files through CDN (CloudFlare, AWS CloudFront)

4. **Database (if needed later):**
   - Add database connection pooling
   - Use connection pooling for external APIs

## Troubleshooting

### App won't start
- Check environment variables are set
- Verify API key is correct
- Check logs: `journalctl -u weather-fishing-bot -f`

### 401 Errors
- Verify API key is set correctly
- Check API key is activated (wait 10-15 min after creation)
- Test API key directly with curl

### High Memory Usage
- Reduce number of workers
- Check for memory leaks
- Enable `max_requests` in gunicorn config

### Slow Response Times
- Increase number of workers
- Add caching layer
- Check network connectivity to OpenWeatherMap API

## Backup and Recovery

1. **Backup Configuration:**
   - Backup `.env` file (securely)
   - Backup deployment scripts

2. **Recovery:**
   - Restore environment variables
   - Reinstall dependencies
   - Restart service

## Updates and Maintenance

1. **Update Dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

2. **Restart Service:**
```bash
sudo systemctl restart weather-fishing-bot
```

3. **Monitor Logs:**
```bash
sudo journalctl -u weather-fishing-bot -f
```

## Support

For issues or questions:
- Check logs for error messages
- Verify API key is working
- Test health endpoint
- Review OpenWeatherMap API status

