import socket
import subprocess


def ping_host(ip):
    """
    Check whether a host is reachable.
    """
    try:
        result = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            text=True
        )

        return result.returncode == 0

    except Exception:
        return False


def reverse_dns(ip):
    """
    Perform reverse DNS lookup.
    """
    try:
        hostname = socket.gethostbyaddr(ip)[0]
        return hostname

    except Exception:
        return "Unknown"


def discover_host(ip):
    """
    Gather basic information about the target.
    """
    return {
        "ip": ip,
        "hostname": reverse_dns(ip),
        "active": ping_host(ip)
    }


def get_ip_from_hostname(hostname):
    """
    Convert hostname to IP.
    """
    try:
        return socket.gethostbyname(hostname)

    except Exception:
        return None


if __name__ == "__main__":

    target = input("Enter IP or Hostname: ").strip()

    ip = get_ip_from_hostname(target)

    if ip:
        print(f"\nResolved IP: {ip}")

        info = discover_host(ip)

        print("\nHost Information")
        print("-" * 40)
        print(f"IP Address : {info['ip']}")
        print(f"Hostname   : {info['hostname']}")
        print(f"Active     : {info['active']}")

    else:
        print("Could not resolve hostname.")