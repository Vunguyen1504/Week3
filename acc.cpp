#include <ArduinoIoTCloud.h>
#include <Arduino_ConnectionHandler.h>
#include <Arduino_LSM6DS3.h>
#include "thingProperties.h"

float accelX;
float accelY;
float accelZ;

void setup() {
  Serial.begin(9600);
  while (!Serial);

  initProperties();  // Initializes IoT cloud variables
  ArduinoCloud.begin(ArduinoIoTPreferredConnection);

  setDebugMessageLevel(2);
  ArduinoCloud.printDebugInfo();

  if (!IMU.begin()) {
    Serial.println("Failed to initialize IMU!");
    while (1);
  }

  Serial.println("IMU ready");
}

void loop() {
  ArduinoCloud.update();  // Keep the connection alive and sync data

  if (IMU.accelerationAvailable()) {
    IMU.readAcceleration(accelX, accelY, accelZ);

    // Print to Serial Monitor
    Serial.println(String(accelX) + ", " + String(accelY) + ", " + String(accelZ));
  }

  delay(1000);  // 1 reading per second
}
