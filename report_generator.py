import json

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def generate_json(data, filename):

    with open(filename, "w") as file:
        json.dump(
            data,
            file,
            indent=4
        )


def generate_txt(data, filename):

    with open(filename, "w") as file:

        file.write(
            "VULNERABILITY SCAN REPORT\n"
        )

        file.write(
            "=" * 60 + "\n\n"
        )

        file.write(
            json.dumps(
                data,
                indent=4
            )
        )


def generate_pdf(data, filename):

    doc = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Vulnerability Scan Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 12)
    )

    content.append(
        Paragraph(
            f"Target: {data.get('target', 'Unknown')}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 12)
    )

    content.append(
        Paragraph(
            f"Services Found: {len(data.get('services', []))}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 12)
    )

    for vuln in data.get("vulnerabilities", []):

        text = (
            f"<b>Service:</b> {vuln.get('service', 'Unknown')}<br/>"
            f"<b>Port:</b> {vuln.get('port', 'N/A')}<br/>"
            f"<b>Risk:</b> {vuln.get('risk', 'Unknown')}<br/>"
            f"<b>Issue:</b> {vuln.get('issue', 'N/A')}<br/>"
            f"<b>Mitigation:</b> {vuln.get('mitigation', 'N/A')}<br/><br/>"
        )

        content.append(
            Paragraph(
                text,
                styles["BodyText"]
            )
        )

    doc.build(content)