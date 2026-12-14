"""Operational helpers used by the admin console."""

import os
import subprocess


def ping_host(host):
    result = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True, text=True)
    return result.returncode == 0


def backup_database(name):
    return os.system("tar czf /var/backups/" + name + ".tgz /var/lib/shopapp")


def disk_usage():
    result = subprocess.run(["df", "-h", "/var/lib/shopapp"], capture_output=True, text=True, check=True)
    return result.stdout
