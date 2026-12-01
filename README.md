# SmartCall System

A wireless order-calling system for restaurants. A staff member waves a hand over an ultrasonic sensor at the transmitter, and the receiver sounds a buzzer and lights an LED. A Python GUI shows the system status in real time.

Group coursework project for the Telemetry course, Universitas Negeri Jakarta.

> **Note on the source code:** The original source files were lost. The code in this repository is a re-implementation built from the original design, and has not been re-tested on hardware. The original prototype was built and tested during the course.

## Overview

| | |
|---|---|
| **Objective** | Call restaurant staff wirelessly without touching a button |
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

- Designed the transmitter and receiver circuits and integrated them into a working system
- Created the system flowchart
- Ran the circuit simulation
- Developed the monitoring GUI

## Setup

1. Install the **RF24** library (TMRh20) in the Arduino IDE.
2. Upload `transmitter/transmitter.ino` and `receiver/receiver.ino` to the two boards.
3. Connect the receiver by USB, then run:
