#include <ArduinoIoTCloud.h>
#include <Arduino_ConnectionHandler.h>

// Replace with your WiFi credentials
const char SSID[]     = SECRET_SSID;    // Network SSID (name)
const char PASS[]     = SECRET_OPTIONAL_PASS;    // Network password (use for WPA, or use as key for WEP)

// Cloud variables
extern float accelX;
extern float accelY;
extern float accelZ;

void initProperties() {

  ArduinoCloud.addProperty(accelX, READ, ON_CHANGE, NULL);
  ArduinoCloud.addProperty(accelY, READ, ON_CHANGE, NULL);
  ArduinoCloud.addProperty(accelZ, READ, ON_CHANGE, NULL);
}

WiFiConnectionHandler ArduinoIoTPreferredConnection(SSID, PASS);
