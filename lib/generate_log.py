
from datetime import datetime
import os


def generate_log(data):
    # Step 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    # Step 2: Generate today's filename
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # Step 3: Write entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: Print confirmation
    print(f"Log file '{filename}' created successfully.")

    # Step 5: Return filename
    return filename
