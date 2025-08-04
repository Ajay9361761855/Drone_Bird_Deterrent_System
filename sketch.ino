#include <Arduino.h>
long duration;
int distance;
bool deterrent_active = false;

struct Sensor {
  int trig;
  int echo;
  long readDistance() {
    digitalWrite(trig, LOW);
    delayMicroseconds(2);
    digitalWrite(trig, HIGH);
    delayMicroseconds(10);
    digitalWrite(trig, LOW);
    duration = pulseIn(echo, HIGH, 30000);
    if (duration == 0) return 10000;
    return duration * 0.034 / 2;
  }
};

Sensor sensors[4] = {
  {5, 18}, {17, 16}, {27, 26}, {25, 33}
};

const int LED_PIN = 19;
const int BUZZER_PIN = 21;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  for (int i = 0; i < 4; i++) {
    pinMode(sensors[i].trig, OUTPUT);
    pinMode(sensors[i].echo, INPUT);
  }
}

void loop() {
  deterrent_active = false;
  for (int i = 0; i < 4; i++) {
    int d = sensors[i].readDistance();
    Serial.printf("Sensor %d distance: %d cm\n", i+1, d);
    if (d > 0 && d <= 300) {
      deterrent_active = true;
    }
  }
  if (deterrent_active) {
    // Strobe effect
    if (millis() % 500 < 250) digitalWrite(LED_PIN, HIGH);
    else digitalWrite(LED_PIN, LOW);
    tone(BUZZER_PIN, 2000);  // buzzer on
  } else {
    digitalWrite(LED_PIN, LOW);
    noTone(BUZZER_PIN);
  }
  delay(200);
}
