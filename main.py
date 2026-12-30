import subprocess
import sys

# Run data analysis
subprocess.run([sys.executable, "analysis.py"], check=True)

# Generate PDF report
subprocess.run([sys.executable, "report.py"], check=True)