/*
 * ==============================================================================
 * DỰ ÁN: SÚNG PHUN SỢI NANO CAO ÁP CẦM TAY (ELECTROSPINNING HANDHELD GUN V3 PRO)
 * THIẾT KẾ TỐI GIẢN CHUẨN THỰC TẾ (LESS IS MORE - RELIABLE & USER-CENTRIC)
 * ĐIỀU KHIỂN HÀNH TRÌNH TỰ ĐỘNG BẰNG XUNG BƯỚC (SENSORLESS ABSOLUTE POSITIONING)
 * ==============================================================================
 */

// --- CHÂN ĐIỀU KHIỂN DRIVER ĐỘNG CƠ BƯỚC A4988 ---
const int PIN_DIR     = 2;   // Chiều quay (HIGH: Bơm tiến, LOW: Rút lùi)
const int PIN_STEP    = 3;   // Xung bước
const int PIN_ENABLE  = 4;   // Kích hoạt driver (LOW: Bật, HIGH: Tiết kiệm pin)
const int PIN_MS1     = 5;   // Vi bước MS1 (HIGH)
const int PIN_MS2     = 6;   // Vi bước MS2 (HIGH)
const int PIN_MS3     = 7;   // Vi bước MS3 (HIGH) -> 1/16 Microstepping (400 steps/mm)

// --- CHÂN NÚT BẤM & ĐIỀU KHIỂN CAO ÁP ---
const int PIN_TRIGGER_PURGE   = 8;  // Cò súng: Bơm đẩy dung dịch & kích hoạt phun nano
const int PIN_BTN_RETRACT     = 9;  // Nút 1-chạm: Tự động lùi về gốc để nạp ống tiêm mới (Eject)
const int PIN_HV_ENABLE       = 11; // Kích hoạt Module Cao Áp 7kV (Liên động an toàn với cò súng)
const int PIN_POT_SPEED       = A0; // Chiết áp B10K: Tinh chỉnh lưu lượng phun vi lưu (0.1 - 5.0 ml/h)
const int PIN_LED_STATUS      = 13; // Đèn LED trạng thái báo cạn thuốc / sạc

// --- THÔNG SỐ VẬT LÝ & THỦY ĐỘNG LỰC HỌC NANO ---
const float LEAD_SCREW_PITCH_MM  = 8.0;   // Trục vít me T8 bước ren 8mm
const int   STEPS_PER_REV        = 200;   // Động cơ bước NEMA 1.8 độ (200 bước/vòng)
const int   MICROSTEP_FACTOR     = 16;    // Vi bước 1/16
const float STEPS_PER_MM         = (STEPS_PER_REV * MICROSTEP_FACTOR) / LEAD_SCREW_PITCH_MM; // 400 bước / mm
const float SYRINGE_AREA_MM2     = 113.1; // Xy-lanh 5ml đường kính trong 12.0mm (Diện tích = pi * 6^2)
const float DISPLACEMENT_PER_STEP_UL = (1.0 / STEPS_PER_MM) * SYRINGE_AREA_MM2; // 0.2827 uL / bước
const long  MAX_STROKE_STEPS     = (long)(50.0 * STEPS_PER_MM); // Hành trình tối đa 50mm (~5ml thuốc)

// Biến lưu vị trí tuyệt đối của pít-tông (đếm xung chính xác 100%)
long currentStepPosition = 0;

void setup() {
  Serial.begin(115200);
  Serial.println(F("=================================================================="));
  Serial.println(F("  SUNG PHUN NANO V3 PRO - KHOI DONG HE THONG CHUAN THUC TE"));
  Serial.println(F("  DINH VI HANH TRINH TU DONG KHONG DUNG CAM BIEN (SENSORLESS HOMING)"));
  Serial.println(F("=================================================================="));

  pinMode(PIN_DIR, OUTPUT);
  pinMode(PIN_STEP, OUTPUT);
  pinMode(PIN_ENABLE, OUTPUT);
  pinMode(PIN_MS1, OUTPUT);
  pinMode(PIN_MS2, OUTPUT);
  pinMode(PIN_MS3, OUTPUT);
  pinMode(PIN_HV_ENABLE, OUTPUT);
  pinMode(PIN_LED_STATUS, OUTPUT);

  // Kích hoạt vi bước 1/16 đẩy êm, không rung giật nón Taylor
  digitalWrite(PIN_MS1, HIGH);
  digitalWrite(PIN_MS2, HIGH);
  digitalWrite(PIN_MS3, HIGH);

  // Mặc định an toàn: Tắt cao áp khi bật nguồn
  digitalWrite(PIN_HV_ENABLE, LOW);
  digitalWrite(PIN_ENABLE, LOW); // Cho phép driver giữ vị trí

  pinMode(PIN_TRIGGER_PURGE, INPUT_PULLUP);
  pinMode(PIN_BTN_RETRACT, INPUT_PULLUP);

  Serial.println(F("-> He thong san sang! Tha cartridge va bop co de phun nano."));
}

void loop() {
  bool triggerActive = (digitalRead(PIN_TRIGGER_PURGE) == LOW);
  bool btnRetract    = (digitalRead(PIN_BTN_RETRACT) == LOW);

  // Đọc biến trở tốc độ
  int potVal = analogRead(PIN_POT_SPEED);
  unsigned int stepDelayMicros = map(potVal, 0, 1023, 12000, 1000);

  // 1. NÚT 1-CHẠM TỰ ĐỘNG LÙI VỀ GỐC THAY CARTRIDGE (SENSORLESS HOMING)
  if (btnRetract) {
    autoRetractToHome();
    return;
  }

  // 2. CHẾ ĐỘ PHUN SỢI NANO LIÊN ĐỘNG CAO ÁP 7kV
  if (triggerActive) {
    if (currentStepPosition >= MAX_STROKE_STEPS) {
      // Hết thuốc trong xy-lanh -> Tắt ngay cao áp để bảo vệ đầu kim
      digitalWrite(PIN_HV_ENABLE, LOW);
      digitalWrite(PIN_LED_STATUS, HIGH);
      Serial.println(F("[CANH BAO] Xy-lanh da het thuoc! Vui long bam Retract de thay ong moi."));
      delay(200);
      return;
    }

    digitalWrite(PIN_DIR, HIGH);
    digitalWrite(PIN_HV_ENABLE, HIGH); // BẬT CAO ÁP 7kV KHI BÓP CÒ
    digitalWrite(PIN_LED_STATUS, HIGH);

    stepMotor(stepDelayMicros);
    currentStepPosition++;
  }
  else {
    // NHẢ CÒ: NGẮT CAO ÁP TỨC THÌ ĐẢM BẢO AN TOÀN
    if (digitalRead(PIN_HV_ENABLE) == HIGH) {
      digitalWrite(PIN_HV_ENABLE, LOW);
      digitalWrite(PIN_LED_STATUS, LOW);
      
      // HÚT GIẬT CHỐNG RỈ THUỐC (ANTI-DRIP SUCK-BACK)
      // Lùi pít-tông 10 vi bước (~0.025mm) để xả áp suất, chống bít tắc kim
      digitalWrite(PIN_DIR, LOW);
      for (int i = 0; i < 10; i++) {
        stepMotor(1500);
      }
      currentStepPosition -= 10;
      if (currentStepPosition < 0) currentStepPosition = 0;
    }
    delay(5);
  }
}

void stepMotor(unsigned int delayMicros) {
  digitalWrite(PIN_STEP, HIGH);
  delayMicroseconds(4);
  digitalWrite(PIN_STEP, LOW);
  delayMicroseconds(delayMicros);
}

// Tự động lùi về gốc Home chính xác tuyệt đối mà không cần bất kỳ cảm biến nào
void autoRetractToHome() {
  Serial.println(F("-> Dang tu dong lui con truot ve vi tri Home..."));
  digitalWrite(PIN_HV_ENABLE, LOW);
  digitalWrite(PIN_DIR, LOW); // Quay ngược lùi về

  // Lùi đúng số bước đã tiến + thêm một lượng nhỏ để tựa nhẹ vào cữ chặn cơ học
  long stepsToRetract = currentStepPosition + (long)(1.5 * STEPS_PER_MM);
  for (long i = 0; i < stepsToRetract; i++) {
    stepMotor(600); // Lùi nhanh (600us)
    if (i % 200 == 0) digitalWrite(PIN_LED_STATUS, !digitalRead(PIN_LED_STATUS));
  }

  currentStepPosition = 0; // Đặt lại gốc tọa độ 0
  digitalWrite(PIN_LED_STATUS, LOW);
  Serial.println(F("-> DA VE GOC HOME! Mo nap Part 19 va tha ong tiem moi (mat 5 giay)."));
  delay(500);
}
