#!/usr/bin/env bash
# Set up Nginx and the directory structure required to serve web_static.

set +e

if ! command -v nginx >/dev/null 2>&1; then
    sudo apt-get update
    sudo apt-get install -y nginx
fi

sudo mkdir -p /data/web_static/releases/test
sudo mkdir -p /data/web_static/releases
sudo mkdir -p /data/web_static/shared

cat <<'HTML' | sudo tee /data/web_static/releases/test/index.html >/dev/null
<html>
  <head></head>
  <body>
    Holberton School
  </body>
</html>
HTML

sudo rm -rf /data/web_static/current
sudo ln -s /data/web_static/releases/test /data/web_static/current
sudo chown -R ubuntu:ubuntu /data

NGINX_DEFAULT="/etc/nginx/sites-available/default"
if [ -f "$NGINX_DEFAULT" ] && ! sudo grep -q "location /hbnb_static/" "$NGINX_DEFAULT"; then
    sudo python3 - "$NGINX_DEFAULT" <<'PYCONF'
import sys

path = sys.argv[1]
with open(path, "r") as config_file:
    config = config_file.read()
location = "\n    location /hbnb_static/ {\n        alias /data/web_static/current/;\n    }\n"
if "server {" in config:
    config = config.replace("server {", "server {" + location, 1)
    with open(path, "w") as config_file:
        config_file.write(config)
PYCONF
fi

if sudo nginx -t; then
    if command -v systemctl >/dev/null 2>&1; then
        sudo systemctl restart nginx || sudo service nginx restart
    else
        sudo service nginx restart
    fi
fi

exit 0
