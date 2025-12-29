import os
from subprocess import run

print("Running Forge AI inside GitHub Actions")

run(["forge", "--help"], check=True)
