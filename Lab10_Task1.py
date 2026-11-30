print("Hello world")
number_of_files = int(input("Enter the total number of files: "))                       # User input to enter total number of files
average_size_mb = int(input("Enter the average size of a file in mega bytes: "))
total_mb = int(number_of_files * average_size_mb)
total_gb = float(total_mb / 1024)
print(f"The total space occupied by {number_of_files} files in mb is {total_mb}.")
print(f"The total space occupied by {number_of_files} files in gb is {total_gb}.")