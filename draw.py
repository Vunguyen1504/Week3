import matplotlib.pyplot as plt
import csv
from datetime import datetime

# Lists to store the data
timestamps = []
x_accelerations = []
y_accelerations = []
z_accelerations = []

# --- Configuration ---
CSV_FILENAME = "accelerometer_log.csv" # <--- UPDATED FILENAME HERE!

# Open the CSV log file
try:
    with open(CSV_FILENAME, "r") as file:
        reader = csv.reader(file)

        # Skip the header row
        header = next(reader, None)
        if header is None:
            print(f"Error: The CSV file '{CSV_FILENAME}' is empty.")
            exit()
        # Optional: Add a check to verify the header matches expected columns
        expected_header = ["Timestamp", "X_Acceleration", "Y_Acceleration", "Z_Acceleration"]
        if header != expected_header:
            print(f"Warning: CSV header might not match expected. Expected: {expected_header}, Found: {header}")
            # You might want to add more robust error handling or user prompts here
            # depending on how critical it is for the header to match.

        for row in reader:
            try:
                # Expecting format: "YYYY-MM-DD HH:MM:SS.mmm", X_Accel, Y_Accel, Z_Accel
                timestamp_str = row[0]
                x_accel = float(row[1])
                y_accel = float(row[2])
                z_accel = float(row[3])

                # Parse timestamp (handle milliseconds if present, otherwise just seconds)
                # datetime.fromisoformat can handle different ISO 8601 formats
                timestamp = datetime.fromisoformat(timestamp_str)

                timestamps.append(timestamp)
                x_accelerations.append(x_accel)
                y_accelerations.append(y_accel)
                z_accelerations.append(z_accel)

            except (ValueError, IndexError) as e:
                print(f"Skipping malformed row: {row} | Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred while processing row: {row} | Error: {e}")

except FileNotFoundError:
    print(f"Error: The file '{CSV_FILENAME}' was not found.")
    print("Please ensure it's in the same directory as this Python script and has been created.")
    print("Run your data collection script first, ensuring it saves to this filename.")
    exit()
except Exception as e:
    print(f"An error occurred while opening or reading the file: {e}")
    exit()

if not timestamps:
    print("No valid data was successfully loaded from the CSV file. Cannot create plot.")
    exit()

# Plot the data
plt.figure(figsize=(12, 7)) # Larger figure for better readability

# Plot each acceleration axis on the SAME set of axes
plt.plot(timestamps, x_accelerations, label='X Acceleration', marker='.', linestyle='-', markersize=4)
plt.plot(timestamps, y_accelerations, label='Y Acceleration', marker='.', linestyle='-', markersize=4)
plt.plot(timestamps, z_accelerations, label='Z Acceleration', marker='.', linestyle='-', markersize=4)

plt.title("Accelerometer Data Over Time", fontsize=16)
plt.xlabel("Timestamp", fontsize=12)
plt.ylabel("Acceleration (g)", fontsize=12) # Accelerometer data is typically in 'g' (gravitational force)
plt.xticks(rotation=45, ha='right') # Rotate and align labels for better visibility
plt.grid(True, linestyle='--', alpha=0.7) # Add a grid for easier reading
plt.legend(fontsize=10) # Show legend to differentiate lines
plt.tight_layout() # Adjust layout to prevent labels from overlapping

# Save the plot
PLOT_FILENAME = "accelerometer_plot.png" # You can keep this name, it's for the image file
plt.savefig(PLOT_FILENAME)
print(f"Plot saved to {PLOT_FILENAME}")

# Show the plot
plt.show()
