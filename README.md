# SmartCall System

A wireless order-calling system for restaurants. A staff member waves a hand over an ultrasonic sensor at the transmitter, and the receiver sounds a buzzer and lights an LED. A Python GUI shows the system status in real time.

Group coursework project for the Telemetry course, Universitas Negeri Jakarta.

## Overview

| | |
|---|---|
| **Objective** | SmartCall restaurant wireless |
| **Type** | Group project |
| **Status** | Original prototype built and tested; code in this repo rebuilt |

## How it works

1. **Transmitter (Arduino Uno):** the HC-SR04 sensor detects a hand within 15 cm and sends a message through the NRF24L01 module (2.4 GHz). A 3-second cooldown prevents repeated calls.
2. **Receiver (Arduino Uno):** the NRF24L01 receives the message and turns on the buzzer and LED for 2 seconds, and sends status data to the PC over USB serial.
3. **GUI (Python):** shows the receiver connection status, last message, call status, total calls, last call time, and an activity log, with a reset-counter button.

## Circuit and prototype

| Transmitter circuit | Receiver circuit |
|---|---|
| ![Transmitter circuit](images/rangkaian-transmitter.png) | ![Receiver circuit](images/rangkaian-receiver.png) |

| Transmitter prototype | Receiver prototype |
|---|---|
| ![Transmitter](images/transmitter.png) | ![Receiver](images/receiver.png) |

## Monitoring GUI

![SmartCall GUI](images/gui.png)

## Hardware

- 2x Arduino Uno
- HC-SR04 ultrasonic sensor
- 2x NRF24L01 module
- Active buzzer, LED with resistor

## Software

- Arduino IDE (RF24 library)
- Python (tkinter, pyserial)

## My contribution

In this two-person project, I was responsible for the system design, circuit integration and monitoring interface:

- **Circuit design and integration:** Designed the transmitter circuit (ultrasonic sensor and NRF24L01 wireless module) and the receiver circuit (NRF24L01 module with buzzer and LED indicators), and integrated both into a working wireless calling system.
- **System flowchart:** Created the system flowchart that describes how the transmitter detects a call and how the receiver responds.
- **Circuit simulation:** Ran the circuit simulation to verify the design before assembling the hardware.
- **Monitoring GUI:** Developed the monitoring GUI that displays the receiver connection status, the last message, the call status, the number of calls and an activity log.

**Skills applied:** circuit design, wireless communication (NRF24L01), sensor integration (HC-SR04), system flowcharting, circuit simulation, GUI development.

## Setup

1. Install the **RF24** library (TMRh20) in the Arduino IDE.
2. Upload `transmitter/transmitter.ino` and `receiver/receiver.ino` to the two boards.
3. Connect the receiver by USB, then run:
