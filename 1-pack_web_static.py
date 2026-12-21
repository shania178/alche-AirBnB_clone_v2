#!/usr/bin/python3
"""Create a compressed archive of the web_static directory."""

from fabric.api import local, task
from datetime import datetime
import os


@task
def do_pack():
    """Create and return a timestamped archive of the web_static folder."""
    if not os.path.isdir("web_static"):
        return None

    if not os.path.exists("versions"):
        os.makedirs("versions")

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(timestamp)

    result = local("tar -czvf {} web_static".format(archive_path),
                   capture=True)
    if result.succeeded:
        print("web_static packed: {} -> {}Bytes".format(
            archive_path, os.path.getsize(archive_path)))
        return archive_path

    return None
