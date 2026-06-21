import os
import matplotlib.pyplot as plt


def generate_risk_chart(vulnerabilities):

    os.makedirs("reports", exist_ok=True)

    counts = {
        "Low": 0,
        "Medium": 0,
        "High": 0,
        "Critical": 0
    }

    for vuln in vulnerabilities:

        risk = vuln.get("risk", "Low")

        if risk in counts:
            counts[risk] += 1

    plt.figure(figsize=(6, 6))

    plt.pie(
        counts.values(),
        labels=counts.keys(),
        autopct="%1.1f%%"
    )

    plt.title("Risk Distribution")

    plt.savefig(
        "reports/risk_chart.png"
    )

    plt.close()