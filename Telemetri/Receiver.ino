#include <SPI.h>
#include <nRF24L01.h>
#include <RF24.h>

RF24 radio(9, 10); // CE, CSN
const byte alamat[6] = "00001";

const int pinLED = 4;
const int pinBuzzer = 5;

void setup() {
  Serial.begin(9600);
  
  pinMode(pinLED, OUTPUT);
  pinMode(pinBuzzer, OUTPUT);
  
  // Tes awal indikator fisik
  digitalWrite(pinLED, HIGH);
  digitalWrite(pinBuzzer, HIGH);
  delay(500);
  digitalWrite(pinLED, LOW);
  digitalWrite(pinBuzzer, LOW);

  if (!radio.begin()) {
    Serial.println("nRF24L01 tidak terdeteksi!");
    while (1);
  }
  
  radio.openReadingPipe(0, alamat);
  radio.setPALevel(RF24_PA_LOW);
  
  radio.setDataRate(RF24_250KBPS);
  radio.setChannel(100);
  
  radio.startListening(); 
  Serial.println("RECEIVER READY");
}

void loop() {
  if (radio.available()) {
    char pesan[32] = "";
    radio.read(&pesan, sizeof(pesan));
    
    Serial.print("Data Diterima: ");
    Serial.println(pesan);

    if (strcmp(pesan, "CALL") == 0) {
      Serial.println("Mengaktifkan Pager!");
      
      // Indikator Berkedip 5 kali
      for (int i = 0; i < 5; i++) {
        digitalWrite(pinLED, HIGH);
        digitalWrite(pinBuzzer, HIGH);
        delay(300);
        digitalWrite(pinLED, LOW);
        digitalWrite(pinBuzzer, LOW);
        delay(300);
      }
    }
  }
}