#include <SPI.h>
#include <nRF24L01.h>
#include <RF24.h>

RF24 radio(9, 10); // CE, CSN
const byte address[6] = "00001";
const int trigPin = 2;
const int echoPin = 3;

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  if (!radio.begin()) {

    Serial.println("NRF24L01 gagal diinisialisasi!");

    while (1);

  }

  radio.openWritingPipe(address);
  radio.setPALevel(RF24_PA_LOW);

  radio.setDataRate(RF24_250KBPS);
  radio.setChannel(100);
  radio.stopListening();
  Serial.println("TRANSMITTER READY");

}


void loop() {
  long duration;
  float distance;

  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  duration = pulseIn(echoPin, HIGH, 30000);


  if (duration == 0) {

    Serial.println("Sensor tidak terbaca atau di luar jangkauan");

    delay(500);

    return;

  }

  distance = duration * 0.0343 / 2;

  Serial.print("Jarak: ");
  Serial.print(distance);
  Serial.println(" cm");


  if (distance <= 10 && distance > 0) {

    char text[] = "CALL"; // Mengirim pesan "CALL"
    bool success = radio.write(text, sizeof(text)); 
    if (success) {

      Serial.println("Pesanan Dipanggil (Sinyal Terkirim)");

    } else {

      Serial.println("Gagal Mengirim Sinyal (Receiver tidak merespon/mati)");

    }

    delay(2000); 
  }
  delay(200);

}
