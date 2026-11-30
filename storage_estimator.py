student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))  # optional challenge

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60


total_copies = 1 + number_of_backup_copies
total_mb_with_backups = total_mb * total_copies
total_gb_with_backups = total_mb_with_backups / 1024

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Storage with", number_of_backup_copies, "backup copies (MB):", total_mb_with_backups)
print("Storage with backup copies (GB):", total_gb_with_backups)
print("Cldnt find any meaning full change T-T")