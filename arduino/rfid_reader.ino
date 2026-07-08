#include <SPI.h>
#include <MFRC522.h>

#define SS_PIN 10
#define RST_PIN 9
#define GREEN_LED 5
#define RED_LED 6
#define BUZZER 7

MFRC522 rfid(SS_PIN, RST_PIN);

void allOff() {
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, LOW);
  digitalWrite(BUZZER, LOW);
}

void beep(unsigned int durationMs) {
  digitalWrite(BUZZER, HIGH);
  delay(durationMs);
  digitalWrite(BUZZER, LOW);
}

void successSignal() {
  allOff();
  digitalWrite(GREEN_LED, HIGH);
  beep(2000);
  delay(700);
  allOff();
}

void deniedSignal() {
  allOff();
  digitalWrite(RED_LED, HIGH);
  beep(5000);
  delay(700);
  allOff();
}

String formatUID(MFRC522::Uid *uid) {
  String value = "";

  for (byte i = 0; i < uid->size; i++) {
    if (uid->uidByte[i] < 0x10) {
      value += "0";
    }

    value += String(uid->uidByte[i], HEX);

    if (i < uid->size - 1) {
      value += " ";
    }
  }

  value.toUpperCase();
  return value;
}

void handlePcCommand(String command) {
  command.trim();
  command.toUpperCase();

  if (command == "GRANTED") {
    successSignal();
  } else if (command == "DENIED") {
    deniedSignal();
  }
}

bool waitForFeedback(unsigned long timeoutMs) {
  unsigned long startTime = millis();

  while (millis() - startTime < timeoutMs) {
    if (Serial.available() > 0) {
      String command = Serial.readStringUntil('\n');
      handlePcCommand(command);
      return true;
    }
    delay(10);
  }

  return false;
}

void setup() {
  Serial.begin(9600);
  Serial.setTimeout(200);
  SPI.begin();
  rfid.PCD_Init();

  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  allOff();
  Serial.println("READY");
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    handlePcCommand(command);
  }

  if (!rfid.PICC_IsNewCardPresent()) {
    delay(30);
    return;
  }

  if (!rfid.PICC_ReadCardSerial()) {
    delay(30);
    return;
  }

  String uid = formatUID(&rfid.uid);
  Serial.print("UID: ");
  Serial.println(uid);

  waitForFeedback(5000);

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
  delay(800);
}
