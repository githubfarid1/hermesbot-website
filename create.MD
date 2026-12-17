django-admin startproject hermesbot hermesbot-website
python manage.py startapp botui
create database: hermesdb
pip install django-environ
pip install crispy-bootstrap4==2024.1
pip install django-htmx==1.19.0
pip install django-crispy-forms==2.3
pip install django-widget-tweaks==1.5.0
pip install mysqlclient==2.1.0
pip install django-auto-logout==0.5.1
pip install gunicorn

python manage.py migrate

# buat file /etc/systemd/system/app2.socket
[Unit]
Description=gunicorn socket

[Socket]
ListenStream=/run/app2.sock

[Install]
WantedBy=sockets.target

# buat file /etc/systemd/system/app2.service
[Unit]
Description=gunicorn daemon
Requires=app2.socket
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/hermesbot-website
ExecStart=/home/ubuntu/hermesbot-website/venv/bin/gunicorn \
          --access-logfile - \
          --workers 3 \
          --bind unix:/run/app2.sock \
          hermesbot.wsgi:application

[Install]
WantedBy=multi-user.target

# tambahkan port 8081 pada /etc/nginx/site-available/resywebsite
server {
    listen 207.246.74.125:8081 default_server;
    location = /favicon.ico { access_log off; log_not_found off; }
    location /static/ {
        root /home/ubuntu/resybot-website;
        #autoindex on;
        #alias /home/ubuntu/resybot-website/staticfiles;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/gunicorn.sock;
    }
}

# tambahkan port 8082 pada /etc/nginx/site-available/hermeswebsite
server {
    listen 207.246.74.125:8082 default_server;
    ....
}
# aktifkan port 8081 dan 8082 agar dapat di akses

sudo iptables -A INPUT -m state --state NEW -m tcp -p tcp --dport 8081 -j ACCEPT
sudo iptables -A INPUT -m state --state NEW -m tcp -p tcp --dport 8082 -j ACCEPT

pip install -U camoufox[geoip]
python -m camoufox fetch