import sys
import traceback
import datetime
from arduino_iot_cloud import ArduinoCloudClient

DEVICE_ID = ""
SECRET_KEY = ""

log_file = None  # Global file handle

# Efficient callback for accelerometer updates
def on_acceleration_changed(client, value):
    global log_file
    timestamp = datetime.datetime.now().isoformat()
    current_x = client["x_accel"]
    current_y = client["y_accel"]
    current_z = client["z_accel"]
    
    csv_line = f"{timestamp},{current_x},{current_y},{current_z}\n"
    log_file.write(csv_line)
    log_file.flush()  # Write immediately to disk (safe on crash)

def main():
    global log_file
    print("main() function")

  
    log_file = open("accelerometer_log.csv", "a")

    # Set up cloud connection
    client = ArduinoCloudClient(
        device_id=DEVICE_ID,
        username=DEVICE_ID,
        password=SECRET_KEY
    )

    # Register variables and callback
    client.register("x_accel", value=None, on_write=on_acceleration_changed)
    client.register("y_accel", value=None, on_write=on_acceleration_changed)
    client.register("z_accel", value=None, on_write=on_acceleration_changed)

    # Start the client (infinite loop)
    client.start()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
        traceback.print_exc()
    finally:
        if log_file:
            log_file.close()
