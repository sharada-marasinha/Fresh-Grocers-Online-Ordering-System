# Fresh Grocers - Production Deployment Checklist

## Pre-Deployment

### Security
- [ ] Set DEBUG=False in production
- [ ] Generate strong SECRET_KEY
- [ ] Update ALLOWED_HOSTS with production domain
- [ ] Enable HTTPS/SSL
- [ ] Configure CSRF_TRUSTED_ORIGINS
- [ ] Review security middleware settings
- [ ] Set secure cookie settings (SESSION_COOKIE_SECURE, CSRF_COOKIE_SECURE)

### Database
- [ ] Create production MySQL database
- [ ] Configure database connection pooling
- [ ] Set up database backups
- [ ] Run migrations on production database
- [ ] Create superuser for production

### Static Files
- [ ] Run collectstatic
- [ ] Configure CDN for static files (optional)
- [ ] Configure media file storage
- [ ] Set proper file permissions

### Environment Variables
- [ ] Set all required environment variables
- [ ] Configure Twilio credentials
- [ ] Configure email settings (SMTP)
- [ ] Set production database credentials
- [ ] Configure any third-party API keys

### Code Review
- [ ] Remove debug print statements
- [ ] Remove test/development code
- [ ] Review error handling
- [ ] Check for hardcoded credentials
- [ ] Update documentation

## Server Setup

### System Requirements
- [ ] Ubuntu 20.04+ / CentOS 8+ (recommended)
- [ ] Python 3.10+
- [ ] MySQL 8.0+
- [ ] Nginx
- [ ] Supervisor (for process management)

### Installation Steps

1. **Update System**
```bash
sudo apt update
sudo apt upgrade -y
```

2. **Install Python and Dependencies**
```bash
sudo apt install python3.10 python3.10-venv python3-pip python3-dev
sudo apt install mysql-server libmysqlclient-dev
sudo apt install nginx supervisor
```

3. **Create Application User**
```bash
sudo adduser freshgrocers
sudo usermod -aG sudo freshgrocers
```

4. **Setup Application Directory**
```bash
sudo mkdir -p /var/www/freshgrocers
sudo chown freshgrocers:freshgrocers /var/www/freshgrocers
cd /var/www/freshgrocers
```

5. **Clone Repository**
```bash
git clone <your-repo-url> .
```

6. **Create Virtual Environment**
```bash
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

7. **Configure Environment**
```bash
cp .env.example .env
nano .env  # Edit with production settings
```

8. **Run Migrations**
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### Gunicorn Configuration

Create `/etc/supervisor/conf.d/freshgrocers.conf`:
```ini
[program:freshgrocers]
directory=/var/www/freshgrocers
command=/var/www/freshgrocers/venv/bin/gunicorn fresh_grocers.wsgi:application --bind 127.0.0.1:8000 --workers 3
user=freshgrocers
autostart=true
autorestart=true
stderr_logfile=/var/log/freshgrocers/err.log
stdout_logfile=/var/log/freshgrocers/out.log

[group:freshgrocers-app]
programs=freshgrocers
```

Create log directory:
```bash
sudo mkdir -p /var/log/freshgrocers
sudo chown freshgrocers:freshgrocers /var/log/freshgrocers
```

Start supervisor:
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start freshgrocers
```

### Nginx Configuration

Create `/etc/nginx/sites-available/freshgrocers`:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    client_max_body_size 20M;

    location /static/ {
        alias /var/www/freshgrocers/staticfiles/;
    }

    location /media/ {
        alias /var/www/freshgrocers/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/freshgrocers /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### SSL Configuration (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

## Post-Deployment

### Testing
- [ ] Test all user types (Customer, CSR, Delivery Agent)
- [ ] Test order flow end-to-end
- [ ] Test cart functionality
- [ ] Test payment processing (if applicable)
- [ ] Test SMS notifications
- [ ] Test email notifications
- [ ] Test API endpoints
- [ ] Test admin panel
- [ ] Test on different devices/browsers

### Monitoring
- [ ] Set up error logging (Sentry recommended)
- [ ] Configure server monitoring
- [ ] Set up uptime monitoring
- [ ] Configure database monitoring
- [ ] Set up log rotation

### Backup Strategy
- [ ] Database backup schedule
- [ ] Media files backup
- [ ] Application code backup
- [ ] Test backup restoration

### Performance
- [ ] Enable database query optimization
- [ ] Configure caching (Redis/Memcached)
- [ ] Optimize images
- [ ] Enable gzip compression
- [ ] Configure CDN

## Maintenance

### Regular Tasks
- [ ] Update dependencies monthly
- [ ] Review logs weekly
- [ ] Database maintenance
- [ ] Security patches
- [ ] Backup verification

### Update Procedure
```bash
# 1. Pull latest code
git pull origin main

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install new dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Collect static files
python manage.py collectstatic --noinput

# 6. Restart application
sudo supervisorctl restart freshgrocers
```

## Troubleshooting

### Common Issues

**502 Bad Gateway**
- Check if Gunicorn is running: `sudo supervisorctl status freshgrocers`
- Check Gunicorn logs: `sudo tail -f /var/log/freshgrocers/err.log`

**Static files not loading**
- Run collectstatic: `python manage.py collectstatic --noinput`
- Check Nginx configuration
- Verify file permissions

**Database connection errors**
- Check MySQL is running: `sudo systemctl status mysql`
- Verify database credentials in .env
- Check database user permissions

**500 Internal Server Error**
- Check application logs
- Verify all environment variables are set
- Check DEBUG=False isn't hiding errors
- Review recent code changes

## Security Best Practices

- [ ] Keep Django and dependencies updated
- [ ] Use strong passwords for all accounts
- [ ] Limit SSH access
- [ ] Configure firewall (UFW)
- [ ] Regular security audits
- [ ] Monitor for suspicious activity
- [ ] Implement rate limiting
- [ ] Regular backups
- [ ] Use HTTPS only
- [ ] Validate all user input

## Support Contacts

- System Administrator: admin@yourcompany.com
- DevOps Team: devops@yourcompany.com
- Emergency Hotline: +1-XXX-XXX-XXXX

---

**Last Updated**: November 10, 2025
**Version**: 1.0
