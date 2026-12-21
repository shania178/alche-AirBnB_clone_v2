#!/usr/bin/python3
"""Pack and deploy web_static to all configured web servers."""

from fabric.api import env, execute, task
import imp


# Replace the placeholder with the public IP address of web-02.
env.hosts = ['54.144.194.58', '18.130.180.32']
env.user = 'ubuntu'

pack_module = imp.load_source("pack_web_static", "1-pack_web_static.py")
deploy_module = imp.load_source("deploy_web_static",
                                "2-do_deploy_web_static.py")


@task
def deploy():
    """Create an archive and deploy it to both web servers."""
    archive_path = pack_module.do_pack()
    if not archive_path:
        return False

    results = execute(deploy_module.do_deploy,
                      archive_path=archive_path)
    return bool(results) and all(results.values())
