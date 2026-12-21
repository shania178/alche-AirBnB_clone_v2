# AirBnB static deployment

These files implement the four mandatory tasks in **AirBnB clone - Deploy static**.

## Before running

1. Copy the four task files into the root of `alche-AirBnB_clone_v2`.
2. In `2-do_deploy_web_static.py` and `3-deploy_web_static.py`, replace
   `<WEB_02_PUBLIC_IP>` with the actual public IP address of your second web server.
   The first server IP supplied by the project page is `54.144.194.58`.
3. Confirm both instances are running and that your Mac can SSH to them as
   `ubuntu` using the SSH key configured for the project.

## Task 0: prepare both web servers

From the repository root, copy and run the script on each server:

```bash
chmod +x 0-setup_web_static.sh
scp -i ~/.ssh/YOUR_KEY 0-setup_web_static.sh ubuntu@54.144.194.58:/tmp/
ssh -i ~/.ssh/YOUR_KEY ubuntu@54.144.194.58 'chmod +x /tmp/0-setup_web_static.sh && sudo /tmp/0-setup_web_static.sh'
```

Repeat those commands using the second server IP. Check the endpoint:

```bash
curl http://54.144.194.58/hbnb_static/index.html
```

Expected body: `Holberton School`.

## Install the legacy Fabric version

The assignment specifically requests Fabric3 1.14.post1. It is old and may
not install cleanly on modern Python versions. Use a compatible Python 3
environment if your system Python is too new.

```bash
python3 -m pip install Fabric3==1.14.post1
```

## Task 1: create the archive

```bash
chmod +x 1-pack_web_static.py
fab -f 1-pack_web_static.py do_pack
```

A successful run creates `versions/web_static_YYYYMMDDHHMMSS.tgz`.

## Task 2: deploy an existing archive

```bash
chmod +x 2-do_deploy_web_static.py
fab -f 2-do_deploy_web_static.py do_deploy:archive_path=versions/NAME.tgz -i ~/.ssh/YOUR_KEY -u ubuntu
```

Replace `NAME.tgz` with the actual archive filename.

## Task 3: full deployment

```bash
chmod +x 3-deploy_web_static.py
fab -f 3-deploy_web_static.py deploy -i ~/.ssh/YOUR_KEY -u ubuntu
```

Verify both servers:

```bash
curl http://54.144.194.58/hbnb_static/index.html
curl http://SECOND_SERVER_IP/hbnb_static/index.html
```

Do not commit private SSH keys, passwords, or access tokens.
