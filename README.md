# Storage and Transfer Time Calculator

A simple Python script that calculates total file storage requirements, estimated upload times, and total storage needed when accounting for backup copies.

## Features

* **Storage Calculation:** Computes total storage in Megabytes (MB) and Gigabytes (GB) based on file count and average file size.
* **Transfer Time Estimation:** Calculates the ideal upload time in seconds and minutes based on your internet upload speed (Mbps).
* **Backup Storage Planning:** Calculates total storage requirements including additional backup copies.

## Prerequisites

* Python 3.x installed on your system.

## Usage

1. Save the code as `calculator.py` (or any `.py` filename).
2. Open your terminal or command prompt and navigate to the file's directory.
3. Run the script:
   ```bash
   python calculator.py
   ```
4. Follow the on-screen prompts to enter:
   * Your name
   * Number of files
   * Average file size (in MB)
   * Upload speed (in Mbps)
   * Number of desired backup copies

## Example Output

```text
Enter your name: Alex
Enter number of files: 50
Enter average file size in MB: 20.5
Enter upload speed in Mbps: 100
Enter number of backup copies: 2

Student: Alex
Total storage (MB): 1025.0
Approx. total storage (GB): 1.0009765625
Ideal transfer time (seconds): 82.0
Ideal transfer time (minutes): 1.3666666666666667
Storage with 2 backup copies (MB): 3075.0
Storage with backup copies (GB): 3.0029296875
```