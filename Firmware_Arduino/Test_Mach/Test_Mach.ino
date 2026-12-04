/*
 * CODE TEST MẠCH SÚNG PHUN NANO (ARDUINO NANO / ATMEGA328PB)
 * Mở Serial Monitor ở tốc độ 115200 baud để xem thông số trực tiếp.
 */

const int PIN_DIR     = 2;
const int PIN_STEP    = 3;
const int PIN_ENABLE  = 4;
const int PIN_MS1     = 5;
const int PIN_MS2     = 6;
const int PIN_MS3     = 7;

const int PIN_TRIGGER = 8;   // Cò súng (nối GND khi bóp)
const int PIN_RETRACT = 9;   // Nút lùi (nối GND khi bấm)
const int PIN_HV      = 11;  // Kích Cao áp (chỉ bật khi bóp cò)
const int PIN_POT     = A0;  // Chiết áp chỉnh tốc độ
const int PIN_LED     = 13;  // LED báo trạng thái

unsigned long lastPrint = 0;

void setup() {
  Serial.begin(115200);
  Serial.println(F("=== BAT DAU TEST MACH SUNG PHUN NANO ==="));

  pinMode(PIN_DIR, OUTPUT);
  pinMode(PIN_STEP, OUTPUT);
  pinMode(PIN_ENABLE, OUTPUT);
  pinMode(PIN_MS1, OUTPUT);
  pinMode(PIN_MS2, OUTPUT);
  pinMode(PIN_MS3, OUTPUT);
  pinMode(PIN_HV, OUTPUT);
  pinMode(PIN_LED, OUTPUT);

  pinMode(PIN_TRIGGER, INPUT_PULLUP);
  pinMode(PIN_RETRACT, INPUT_PULLUP);

  // Vi bước 1/16
  digitalWrite(PIN_MS1, HIGH);
  digitalWrite(PIN_MS2, HIGH);
  digitalWrite(PIN_MS3, HIGH);

  // Bật driver, tắt cao áp mặc định
  digitalWrite(PIN_ENABLE, LOW);
  digitalWrite(PIN_HV, LOW);
  digitalWrite(PIN_LED, LOW);
}

void stepMotor(int delayUs) {
  digitalWrite(PIN_STEP, HIGH);
  delayMicroseconds(delayUs);
  digitalWrite(PIN_STEP, LOW);
  delayMicroseconds(delayUs);
}

void loop() {
  int potVal = analogRead(PIN_POT);                // 0 - 1023
  int stepDelayUs = map(potVal, 0, 1023, 2500, 300); // Chỉnh tốc độ quay
  bool triggerPressed = (digitalRead(PIN_TRIGGER) == LOW);
  bool retractPressed = (digitalRead(PIN_RETRACT) == LOW);

  if (triggerPressed) {
    digitalWrite(PIN_DIR, HIGH);   // Quay tiến
    digitalWrite(PIN_HV, HIGH);    // Bật cao áp
    digitalWrite(PIN_LED, HIGH);
    stepMotor(stepDelayUs);
  } else if (retractPressed) {
    digitalWrite(PIN_DIR, LOW);    // Quay lùi
    digitalWrite(PIN_HV, LOW);     // Tắt cao áp
    digitalWrite(PIN_LED, HIGH);
    stepMotor(400);                // Lùi nhanh cố định
  } else {
    digitalWrite(PIN_HV, LOW);     // Tắt cao áp
    digitalWrite(PIN_LED, LOW);
  }

  // In trạng thái ra Serial Monitor mỗi 500ms
  if (millis() - lastPrint >= 500) {
    lastPrint = millis();
    Serial.print(F("Chiet ap A0: "));
    Serial.print(potVal);
    Serial.print(F(" | Co sung (D8): "));
    Serial.print(triggerPressed ? F("BOP") : F("THA"));
    Serial.print(F(" | Retract (D9): "));
    Serial.print(retractPressed ? F("NHAN") : F("THA"));
    Serial.print(F(" | Cao ap (D11): "));
    Serial.println(triggerPressed ? F("BAT") : F("TAT"));
  }
}

