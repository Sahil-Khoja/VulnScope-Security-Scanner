import json
import os
from datetime import datetime


def save_scan_history(report):

    os.makedirs(
        "history",
        exist_ok=True
    )

    filename = datetime.now().strftime(
        "history/scan_%Y%m%d_%H%M%S.json"
    )

    with open(
        filename,
        "w"
    ) as file:

        json.dump(
            report,
            file,
            indent=4
        )