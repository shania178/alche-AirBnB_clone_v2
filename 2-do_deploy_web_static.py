#!/usr/bin/python3
"""Distribute a web_static archive to the configured web servers."""

from fabric.api import env, put, run, task
import os


# Replace the placeholder with the public IP address of web-02.
env.hosts = ['54.144.194.58', '18.130.180.32']
env.user = 'ubuntu'


@task
def do_deploy(archive_path):
    """Upload, extract, and activate an archive on each web server."""
    if not archive_path or not os.path.isfile(archive_path):
        return False

    filename = os.path.basename(archive_path)
    if not filename.endswith(".tgz"):
        return False

    release_name = filename[:-4]
    remote_archive = "/tmp/{}".format(filename)
    release_path = "/data/web_static/releases/{}".format(release_name)

    try:
        put(archive_path, remote_archive)
        run("mkdir -p {}".format(release_path))
        run("tar -xzf {} -C {} --strip-components=1".format(
            remote_archive, release_path))
        run("rm -f {}".format(remote_archive))
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_path))
        print("New version deployed!")
        return True
    except Exception as error:
        print("Deployment failed: {}".format(error))
        return False
