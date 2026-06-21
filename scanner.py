import socket
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    5432: "PostgreSQL"
}


def scan_port(ip, port):
    """
    Scan a single TCP port.
    """
    try:
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        result = sock.connect_ex((ip, port))

        if result == 0:

            banner = ""

            try:
                sock.send(b"HELLO\r\n")
                banner = sock.recv(1024).decode(
                    errors="ignore"
                ).strip()

            except Exception:
                pass

            sock.close()

            return {
                "port": port,
                "status": "Open",
                "service": COMMON_PORTS.get(
                    port,
                    "Unknown"
                ),
                "banner": banner
            }

        sock.close()
        return None

    except Exception:
        return None


def scan_target(
    ip,
    start_port,
    end_port
):
    """
    Scan a range of ports.
    """

    results = []

    with ThreadPoolExecutor(
        max_workers=100
    ) as executor:

        futures = [
            executor.submit(
                scan_port,
                ip,
                port
            )
            for port in range(
                start_port,
                end_port + 1
            )
        ]

        for future in futures:

            result = future.result()

            if result:
                results.append(result)

    return sorted(
        results,
        key=lambda x: x["port"]
    )


if __name__ == "__main__":
    target_ip = input("Enter Target IP: ")
    start_port = int(input("Enter Start Port: "))
    end_port = int(input("Enter End Port: "))

    print(f"\nScanning {target_ip}...\n")

    results = scan_target(
        target_ip,
        start_port,
        end_port
    )

    if results:
        print("Open Ports Found:\n")

        for result in results:
            print(
                f"Port: {result['port']} | "
                f"Service: {result['service']} | "
                f"Status: {result['status']}"
            )

            if result["banner"]:
                print(f"Banner: {result['banner']}")

            print("-" * 50)

    else:
        print("No open ports found.")