<p align="center">
  <img src="Project-Thumbnail.png" alt="TechCurious Hand Controlled Flappy Bird" width="100%">
</p>

🐦 Hand-Controlled Flappy Bird Using ESP32 & HC-SR04

Control the Flappy Bird game using your hand movements — no keyboard or mouse required!

This project combines an **ESP32**, an **HC-SR04 Ultrasonic Sensor**, and **Python (Pygame)** to create a touchless gaming experience. The ultrasonic sensor measures the distance of your hand, and the ESP32 sends the distance data to a computer through USB serial communication. Python reads this data and controls the bird in the game.

### 🎬 Project Video Demo

**[▶️ Watch the Project Video on Instagram](https://www.instagram.com/reel/DgiUgBBOtpy/?utm_source=ig_web_copy_link&lqvp=MzRlODBiNWFlZA==&avpt=MzRlODBiNWFlZA==)**

---

## ✨ Features

- 🖐️ Touchless game control using hand movement.
- 📡 Real-time distance measurement with HC-SR04.
- ⚡ ESP32 sends sensor data to the computer.
- 🐦 Control the bird's movement using your hand.
- 💻 Built using Python and Pygame.
- 🎮 No keyboard or mouse needed during gameplay.

## 🧰 Required Components

| Component | Quantity |
|---|---:|
| ESP32 Development Board | 1 |
| HC-SR04 Ultrasonic Sensor | 1 |
| 1kΩ Resistor | 1 |
| 2kΩ Resistor | 1 |
| Jumper Wires | As required |
| USB Cable | 1 |
| Computer / Laptop | 1 |

## 🔌 Circuit Wiring Diagram

The following diagram shows the complete connection between the ESP32 DevKit V1 and HC-SR04 ultrasonic sensor.

![ESP32 HC-SR04 Wiring Diagram](Wiring-Diagram.png)

### Pin Connections

| HC-SR04 | ESP32 |
|---|---|
| VCC | VIN (5V) |
| GND | GND |
| TRIG | GPIO 19 |
| ECHO | GPIO 18 (Voltage Divider) |

**Voltage Divider:**
- ECHO → 1kΩ resistor → GPIO 18
- GPIO 18 → 2kΩ resistor → GND

⚠️ Never connect the HC-SR04 ECHO directly to ESP32 GPIO.

### ⚠️ Important: ECHO Voltage Divider

The HC-SR04 ECHO pin outputs approximately 5V, while ESP32 GPIO pins are 3.3V logic. Use a voltage divider to protect the ESP32.

- HC-SR04 ECHO → 1kΩ resistor → GPIO 18
- GPIO 18 → 2kΩ resistor → GND

**Do not connect the ECHO pin directly to ESP32 GPIO.**

## 🖼️ Wiring Diagram

<!-- Add your wiring diagram here -->

![ESP32 HC-SR04 Wiring Diagram](ESP32-HC-SR04-Wiring-Diagram.png)

## 💻 Software Requirements

- Arduino IDE
- Python 3
- Pygame
- PySerial

### Install Python Libraries

Open Command Prompt or Terminal and run:

```bash
python -m pip install pygame pyserial
```

## ⚙️ How It Works

1. The HC-SR04 ultrasonic sensor detects the distance of your hand.
2. The ESP32 measures the distance and sends it to the computer through USB serial communication.
3. Python reads the incoming distance data using PySerial.
4. Pygame uses the distance readings to control the bird's vertical movement.
5. Move your hand closer or farther from the sensor to control the bird and avoid the pipes!

## 🚀 How to Run the Project

### Step 1: Upload ESP32 Code

1. Open the Arduino IDE.
2. Connect your ESP32 to your computer.
3. Open the Arduino sketch from the `Arduino` folder.
4. Select your ESP32 board and COM port.
5. Upload the code.

### Step 2: Run the Python Game

1. Make sure Python and the required libraries are installed.
2. Close the Arduino Serial Monitor.
3. Open the project folder in VS Code or Command Prompt.
4. Run the Python game using:

```bash
python game.py --port COM8
```

**Note:** Replace `COM8` with your ESP32's actual COM port if it is different.

### Step 3: Play the Game!

Move your hand in front of the ultrasonic sensor and control the bird using your hand movements.

## 📂 Project Structure

```text
Hand-Controlled-Flappy-Bird/
│
├── Arduino/
│   └── ESP32_Ultrasonic.ino
│
├── Python/
│   └── game.py
│
├── Images/
│   ├── Project-Demo.gif
│   └── Wiring-Diagram.png
│
└── README.md
```

## 🛠️ Technologies Used

- **ESP32** – Microcontroller
- **HC-SR04** – Ultrasonic Distance Sensor
- **Python** – Programming Language
- **Pygame** – Game Development
- **PySerial** – Serial Communication

## 👨‍💻 Created By

**TechCurious**

Turning Tech into Curiosity! 🚀

🌐 Website: https://techcurious.in

📺 YouTube: TechCurious

---

⭐ If you like this project, don't forget to star this repository!
