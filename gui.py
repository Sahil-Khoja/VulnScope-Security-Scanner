import os
import threading
from datetime import datetime
from tkinter import messagebox

import customtkinter as ctk

from scanner import scan_target
from reconnaissance import discover_host
from vulnerability_checker import check_vulnerabilities
from report_generator import generate_json, generate_txt, generate_pdf

# Optional imports
try:
    from analytics.charts import generate_risk_chart
except:
    generate_risk_chart = None

try:
    from history.history_manager import save_scan_history
except:
    save_scan_history = None


# ----------------------------
# Theme
# ----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ----------------------------
# GUI Class
# ----------------------------

class VulnerabilityScannerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("VulnScope Security Scanner")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)

        # ----------------------------
        # Title
        # ----------------------------

        self.title_label = ctk.CTkLabel(
            self.root,
            text="VulnScope Security Scanner",
            font=("Arial", 32, "bold")
        )
        self.title_label.pack(pady=15)

        # ----------------------------
        # Dashboard
        # ----------------------------

        self.dashboard_frame = ctk.CTkFrame(self.root)
        self.dashboard_frame.pack(fill="x", padx=20, pady=10)

        self.open_ports_card = ctk.CTkLabel(
            self.dashboard_frame,
            text="Open Ports\n0",
            width=220,
            height=90,
            font=("Arial", 18, "bold")
        )

        self.vuln_card = ctk.CTkLabel(
            self.dashboard_frame,
            text="Vulnerabilities\n0",
            width=220,
            height=90,
            font=("Arial", 18, "bold")
        )

        self.risk_card = ctk.CTkLabel(
            self.dashboard_frame,
            text="Risk Level\nLOW",
            width=220,
            height=90,
            font=("Arial", 18, "bold")
        )

        self.total_scan_card = ctk.CTkLabel(
            self.dashboard_frame,
            text="Total Scans\n0",
            width=220,
            height=90,
            font=("Arial", 18, "bold")
        )

        self.last_scan_card = ctk.CTkLabel(
            self.dashboard_frame,
            text="Last Scan\nNever",
            width=220,
            height=90,
            font=("Arial", 18, "bold")
        )

        self.open_ports_card.grid(row=0, column=0, padx=10, pady=10)
        self.vuln_card.grid(row=0, column=1, padx=10, pady=10)
        self.risk_card.grid(row=0, column=2, padx=10, pady=10)
        self.total_scan_card.grid(row=0, column=3, padx=10, pady=10)
        self.last_scan_card.grid(row=0, column=4, padx=10, pady=10)

        self.total_scans = 0

        # ----------------------------
        # Input Frame
        # ----------------------------

        self.input_frame = ctk.CTkFrame(self.root)
        self.input_frame.pack(pady=10)

        self.target_entry = ctk.CTkEntry(
            self.input_frame,
            width=350,
            placeholder_text="Target IP Address"
        )
        self.target_entry.pack(pady=5)

        self.start_port_entry = ctk.CTkEntry(
            self.input_frame,
            width=350,
            placeholder_text="Start Port"
        )
        self.start_port_entry.pack(pady=5)

        self.end_port_entry = ctk.CTkEntry(
            self.input_frame,
            width=350,
            placeholder_text="End Port"
        )
        self.end_port_entry.pack(pady=5)

        self.target_entry.insert(0, "127.0.0.1")
        self.start_port_entry.insert(0, "1")
        self.end_port_entry.insert(0, "1024")

        # ----------------------------
        # Buttons
        # ----------------------------

        self.scan_button = ctk.CTkButton(
            self.input_frame,
            text="Start Scan",
            command=self.start_scan_thread,
            width=250
        )
        self.scan_button.pack(pady=10)

        self.button_frame = ctk.CTkFrame(self.root)
        self.button_frame.pack(pady=5)

        self.report_button = ctk.CTkButton(
            self.button_frame,
            text="Open Reports Folder",
            command=self.open_reports
        )
        self.report_button.grid(row=0, column=0, padx=10)

        self.chart_button = ctk.CTkButton(
            self.button_frame,
            text="Open Risk Chart",
            command=self.open_chart
        )
        self.chart_button.grid(row=0, column=1, padx=10)

        # ----------------------------
        # Progress Bar
        # ----------------------------

        self.progress = ctk.CTkProgressBar(
            self.root,
            width=900
        )
        self.progress.pack(pady=10)

        self.progress.set(0)

        # ----------------------------
        # Results Box
        # ----------------------------

        self.results_box = ctk.CTkTextbox(
            self.root,
            width=1200,
            height=450
        )
        self.results_box.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    # ----------------------------
    # Utility Log
    # ----------------------------

    def log(self, text):
        self.results_box.insert("end", text + "\n")
        self.results_box.see("end")

    # ----------------------------
    # Open Reports
    # ----------------------------

    def open_reports(self):

        report_path = os.path.abspath("reports")

        if os.path.exists(report_path):
            os.startfile(report_path)

    # ----------------------------
    # Open Chart
    # ----------------------------

    def open_chart(self):

        chart = os.path.abspath(
            "reports/risk_chart.png"
        )

        if os.path.exists(chart):
            os.startfile(chart)

    # ----------------------------
    # Thread
    # ----------------------------

    def start_scan_thread(self):

        self.scan_button.configure(
            state="disabled"
        )

        thread = threading.Thread(
            target=self.run_scan
        )

        thread.daemon = True
        thread.start()

    # ----------------------------
    # Scan Logic
    # ----------------------------

    def run_scan(self):

        try:

            self.results_box.delete(
                "1.0",
                "end"
            )

            target = self.target_entry.get().strip()

            start_port = int(
                self.start_port_entry.get()
            )

            end_port = int(
                self.end_port_entry.get()
            )

            self.progress.set(0.1)

            self.log("=" * 60)
            self.log(f"Scanning Target: {target}")
            self.log("=" * 60)

            # ----------------------------
            # Host Discovery
            # ----------------------------

            host_info = discover_host(target)

            self.progress.set(0.3)

            self.log("")
            self.log("HOST INFORMATION")
            self.log("-" * 40)

            self.log(
                f"IP Address : {host_info.get('ip','N/A')}"
            )

            self.log(
                f"Hostname : {host_info.get('hostname','N/A')}"
            )

            self.log(
                f"Active : {host_info.get('active','N/A')}"
            )

            # ----------------------------
            # Port Scan
            # ----------------------------

            services = scan_target(
                target,
                start_port,
                end_port
            )

            self.progress.set(0.6)

            self.log("")
            self.log("OPEN PORTS")
            self.log("-" * 40)

            for service in services:

                self.log(
                    f"Port {service['port']} "
                    f"({service['service']})"
                )

            # ----------------------------
            # Vulnerabilities
            # ----------------------------

            vulnerabilities = check_vulnerabilities(
                services
            )

            self.progress.set(0.8)

            self.log("")
            self.log("VULNERABILITIES")
            self.log("-" * 40)

            if not vulnerabilities:

                self.log(
                    "No vulnerabilities detected."
                )

                risk_level = "LOW"

            else:

                risk_level = "HIGH"

                for vuln in vulnerabilities:

                    self.log(
                        f"""
Service : {vuln['service']}
Port    : {vuln['port']}
Risk    : {vuln['risk']}
Issue   : {vuln['issue']}
"""
                    )

            # ----------------------------
            # Dashboard Update
            # ----------------------------

            self.open_ports_card.configure(
                text=f"Open Ports\n{len(services)}"
            )

            self.vuln_card.configure(
                text=f"Vulnerabilities\n{len(vulnerabilities)}"
            )

            self.risk_card.configure(
                text=f"Risk Level\n{risk_level}"
            )

            self.total_scans += 1

            self.total_scan_card.configure(
                text=f"Total Scans\n{self.total_scans}"
            )

            current_time = datetime.now().strftime(
                "%H:%M:%S"
            )

            self.last_scan_card.configure(
                text=f"Last Scan\n{current_time}"
            )

            # ----------------------------
            # Report Data
            # ----------------------------

            report = {
                "scan_time": str(datetime.now()),
                "target": target,
                "host_info": host_info,
                "services": services,
                "vulnerabilities": vulnerabilities
            }

            os.makedirs(
                "reports",
                exist_ok=True
            )

            os.makedirs(
                "history",
                exist_ok=True
            )

            # ----------------------------
            # Save Reports
            # ----------------------------

            generate_json(
                report,
                "reports/scan_report.json"
            )

            generate_txt(
                report,
                "reports/scan_report.txt"
            )

            generate_pdf(
                report,
                "reports/scan_report.pdf"
            )

            # ----------------------------
            # Risk Chart
            # ----------------------------

            if generate_risk_chart:

                try:
                    generate_risk_chart(
                        vulnerabilities,
                        "reports/risk_chart.png"
                    )
                except:
                    pass

            # ----------------------------
            # History
            # ----------------------------

            if save_scan_history:

                try:
                    save_scan_history(report)
                except:
                    pass

            self.progress.set(1)

            self.log("")
            self.log("=" * 60)
            self.log("REPORTS GENERATED SUCCESSFULLY")
            self.log("=" * 60)

            messagebox.showinfo(
                "Success",
                "Scan completed successfully."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

        finally:

            self.scan_button.configure(
                state="normal"
            )


if __name__ == "__main__":
    root = ctk.CTk()
    app = VulnerabilityScannerGUI(root)
    root.mainloop()