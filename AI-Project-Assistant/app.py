"""
AI-Based Project Design Assistant - ELECTRONIC SYSTEM ARCHITECTURE
A Flask web app with Hugging Face AI integration that provides:
- Component suggestions via AI analysis
- Procedures and fault detection
- Cost estimation
- Industrial engineering insights
"""

from flask import Flask, render_template, request, jsonify
import json
import os
import time

# Try to load .env file, but don't fail if python-dotenv isn't installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv not installed, will read from environment variables directly
    pass

from services.huggingface_service import analyze_project_with_ai, format_analysis_for_display

app = Flask(__name__)

# Knowledge base of projects with their details
PROJECT_DATABASE = {
    "smart irrigation system": {
        "type": "IoT",
        "components": [
            {"name": "Arduino Microcontroller", "cost": 500, "purpose": "Main controller"},
            {"name": "Soil Moisture Sensor", "cost": 150, "purpose": "Detect soil moisture"},
            {"name": "Water Pump (12V)", "cost": 800, "purpose": "Pump water to plants"},
            {"name": "Relay Module (2-channel)", "cost": 200, "purpose": "Control pump"},
            {"name": "WiFi Module (ESP8266)", "cost": 400, "purpose": "IoT connectivity"},
            {"name": "Power Supply (12V, 2A)", "cost": 600, "purpose": "Power pump"},
            {"name": "Connecting Wires & Jumpers", "cost": 150, "purpose": "Connections"},
            {"name": "PCB Board", "cost": 100, "purpose": "Circuit mounting"},
            {"name": "Resistors & Capacitors", "cost": 200, "purpose": "Circuit components"},
            {"name": "Solenoid Valve", "cost": 500, "purpose": "Water flow control"}
        ],
        "procedure": [
            "Gather all components and verify their working condition",
            "Connect soil moisture sensor to Arduino analog pin A0",
            "Connect water pump relay to Arduino digital pins (control & ground)",
            "Connect power supply to pump and relay module",
            "Upload Arduino code to read sensor and trigger pump based on moisture level",
            "Install WiFi module to Arduino (RX/TX pins) for remote monitoring",
            "Test system with manual water trigger to ensure pump works",
            "Set moisture threshold value and calibrate sensor readings"
        ],
        "faults": [
            "Power supply insufficient - pump draws high current, needs separate 12V supply",
            "Missing relay module - Arduino cannot directly handle pump current",
            "No pull-up resistors on sensor - noisy/unstable readings",
            "Forgot voltage regulator - WiFi module needs 3.3V, not 5V",
            "No protection diode on relay - can destroy Arduino when pump turns off",
            "Sensor not calibrated - wrong soil moisture threshold values"
        ]
    },

    "bluetooth controlled car": {
        "type": "Robotics",
        "components": [
            {"name": "Arduino Uno Microcontroller", "cost": 500, "purpose": "Main controller"},
            {"name": "Bluetooth Module (HC-05)", "cost": 400, "purpose": "Wireless communication"},
            {"name": "DC Motor (3-6V, 100RPM)", "cost": 250, "quantity": 2, "purpose": "Left & right wheels"},
            {"name": "Motor Driver Module (L298N)", "cost": 300, "purpose": "Control motors"},
            {"name": "Li-ion Battery (2S, 7.4V)", "cost": 1200, "purpose": "Power source"},
            {"name": "Caster Wheel", "cost": 150, "purpose": "Front balance wheel"},
            {"name": "Chassis (Robot Car Frame)", "cost": 400, "purpose": "Physical body"},
            {"name": "Jumper Wires", "cost": 100, "purpose": "Connections"},
            {"name": "USB Cable (for programming)", "cost": 150, "purpose": "Code upload"},
            {"name": "Breadboard (Small)", "cost": 80, "purpose": "Circuit assembly"}
        ],
        "procedure": [
            "Assemble the robot chassis and attach DC motors to wheels",
            "Connect motor driver inputs to Arduino digital pins (D5-D8)",
            "Connect HC-05 Bluetooth module to Arduino serial pins (RX=D0, TX=D1)",
            "Connect battery to motor driver and Arduino power pins",
            "Upload Arduino sketch to receive Bluetooth commands and control motors",
            "Download mobile app (MIT App Inventor or ready-made app) for Bluetooth control",
            "Test forward, backward, left, right movements",
            "Calibrate motor speeds for balanced movement"
        ],
        "faults": [
            "Motor driver not connected to battery - motors won't have power",
            "Bluetooth RX/TX pins conflict - upload code fails or Bluetooth doesn't work",
            "Battery voltage too low - weak motor performance and crashes",
            "No current limiting resistor on Bluetooth RX pin - module damaged",
            "Motors turning at different speeds - unbalanced chassis movement",
            "Missing battery protection circuit - short circuit risk"
        ]
    },

    "weather station": {
        "type": "IoT",
        "components": [
            {"name": "Arduino or ESP8266", "cost": 500, "purpose": "Main microcontroller"},
            {"name": "DHT22 Temperature/Humidity Sensor", "cost": 200, "purpose": "Measure temperature & humidity"},
            {"name": "BMP280 Pressure Sensor", "cost": 300, "purpose": "Measure atmospheric pressure"},
            {"name": "Light Sensor (LDR + Resistor)", "cost": 100, "purpose": "Measure light intensity"},
            {"name": "Anemometer (Wind Speed Sensor)", "cost": 800, "purpose": "Measure wind speed"},
            {"name": "Rain Gauge Sensor", "cost": 600, "purpose": "Measure rainfall"},
            {"name": "16x2 LCD Display", "cost": 200, "purpose": "Display weather data"},
            {"name": "SD Card Module", "cost": 150, "purpose": "Data logging"},
            {"name": "Power Supply (5V, 2A)", "cost": 400, "purpose": "Power source"},
            {"name": "Jumper Wires & Resistors", "cost": 250, "purpose": "Connections"}
        ],
        "procedure": [
            "Assemble all sensors and connect to Arduino I2C/SPI/Analog pins",
            "Connect DHT22 to digital pin D4 with pull-up resistor",
            "Connect BMP280 via I2C (SDA to A4, SCL to A5)",
            "Connect LCD display in 4-bit mode to digital pins",
            "Upload sensor reading code to Arduino",
            "Calibrate all sensors and check readings accuracy",
            "Add data logging to SD card with timestamp",
            "Create dashboard to display temperature, humidity, pressure, wind, rain"
        ],
        "faults": [
            "I2C address conflict between BMP280 and other I2C devices",
            "DHT22 timing issues - needs precise 1-2 microsecond timing",
            "LCD not showing data - incorrect pin connections or timing issues",
            "Wind sensor not spinning freely - mechanical obstruction",
            "Rain gauge stuck - debris blocking the sensor",
            "No power protection - power surge can damage sensors"
        ]
    },

    "face recognition door lock": {
        "type": "IoT",
        "components": [
            {"name": "Raspberry Pi 4", "cost": 3500, "purpose": "Main processor for face recognition"},
            {"name": "Camera Module (5MP)", "cost": 1500, "purpose": "Capture images"},
            {"name": "Electric Solenoid Lock", "cost": 1200, "purpose": "Electronic door lock"},
            {"name": "Relay Module (Single Channel)", "cost": 150, "purpose": "Control lock"},
            {"name": "Power Supply (12V, 3A)", "cost": 800, "purpose": "Power lock & Pi"},
            {"name": "LCD Touchscreen (7-inch)", "cost": 3000, "purpose": "Display & interface"},
            {"name": "IR Sensor (PIR Motion)", "cost": 200, "purpose": "Detect presence"},
            {"name": "Buzzer", "cost": 80, "purpose": "Audio feedback"},
            {"name": "Resistors & Diodes", "cost": 200, "purpose": "Protection circuits"},
            {"name": "Aluminum Casing", "cost": 500, "purpose": "Enclosure"}
        ],
        "procedure": [
            "Set up Raspberry Pi with Raspbian OS and install OpenCV library",
            "Connect camera module to Camera Serial Interface (CSI) port",
            "Connect relay module to GPIO pins for lock control",
            "Connect LCD touchscreen via HDMI",
            "Capture face images of authorized users (minimum 50 per person)",
            "Train face recognition model using OpenCV to recognize registered faces",
            "Write Python code to continuously capture video and recognize faces",
            "Integrate relay trigger when authorized face detected"
        ],
        "faults": [
            "Poor lighting - face recognition fails in dark conditions",
            "Model not trained on diverse angles - recognizes only frontal faces",
            "Relay coil draws high current - damages Pi GPIO pins without transistor",
            "No timeout mechanism - lock stays open indefinitely if code crashes",
            "Solenoid consumes excessive power - separate power supply needed",
            "Face spoofing vulnerability - can unlock with printed photo"
        ]
    },

    "line follower robot": {
        "type": "Robotics",
        "components": [
            {"name": "Arduino Uno", "cost": 500, "purpose": "Main controller"},
            {"name": "IR Sensor Module (5-pair)", "cost": 400, "purpose": "Detect black line"},
            {"name": "DC Motor (3-6V, 100RPM)", "cost": 250, "quantity": 2, "purpose": "Wheel motors"},
            {"name": "Motor Driver (L298N)", "cost": 300, "purpose": "Control motors"},
            {"name": "9V Battery Pack", "cost": 400, "purpose": "Power source"},
            {"name": "Robot Chassis", "cost": 350, "purpose": "Robot body"},
            {"name": "Caster Wheel", "cost": 150, "purpose": "Balance wheel"},
            {"name": "Jumper Wires", "cost": 100, "purpose": "Connections"},
            {"name": "Breadboard", "cost": 80, "purpose": "Circuit assembly"},
            {"name": "Resistors (10k ohm)", "cost": 50, "purpose": "Sensor circuit"}
        ],
        "procedure": [
            "Assemble chassis and mount motors with wheels and caster",
            "Mount IR sensor module at front bottom to detect line",
            "Connect 5 IR sensors to Arduino analog pins (A0-A4)",
            "Connect motor driver to Arduino digital pins and battery",
            "Upload line-following algorithm to Arduino",
            "Calibrate sensor sensitivity for black line detection",
            "Test on simple black line track and verify steering",
            "Optimize motor speeds and sensor threshold for smooth following"
        ],
        "faults": [
            "Sensors not aligned at same height - detects uneven line",
            "Motor speeds imbalanced - robot drifts instead of following straight",
            "Insufficient battery voltage - slow sensor response time",
            "No speed control - robot too fast, misses line at turns",
            "Sensor shine/reflection issues - false positives in bright light",
            "No motor current limiting - short circuit risk"
        ]
    },

    "motion sensor security system": {
        "type": "IoT",
        "components": [
            {"name": "Arduino Uno", "cost": 500, "purpose": "Main microcontroller"},
            {"name": "PIR Motion Sensor (HC-SR501)", "cost": 250, "purpose": "Detect motion"},
            {"name": "Buzzer (12V)", "cost": 100, "purpose": "Sound alarm"},
            {"name": "LED (Red, Green)", "cost": 50, "purpose": "Status indicators"},
            {"name": "Relay Module (Single Channel)", "cost": 150, "purpose": "Control buzzer/lamp"},
            {"name": "Power Supply (5V, 2A)", "cost": 400, "purpose": "Power source"},
            {"name": "Resistors (1k, 10k ohm)", "cost": 100, "purpose": "Circuit components"},
            {"name": "Jumper Wires", "cost": 100, "purpose": "Connections"},
            {"name": "Mobile Push Notification Module", "cost": 0, "purpose": "Alert via app (optional)"},
            {"name": "Enclosure Box", "cost": 200, "purpose": "Housing"}
        ],
        "procedure": [
            "Connect PIR sensor to Arduino digital pin D2",
            "Connect relay module to Arduino digital pin D3 for buzzer control",
            "Connect green LED to pin D5 (system active) and red LED to pin D4 (alarm)",
            "Connect buzzer through relay to 12V power supply",
            "Upload code to detect motion and trigger alarm",
            "Calibrate PIR sensor warm-up time and detection range",
            "Test motion detection in various lighting conditions",
            "Add timer to sound alarm for 30 seconds then auto-stop"
        ],
        "faults": [
            "PIR sensor not warmed up - false motion detection for first 30-60 seconds",
            "Motion sensor sensitivity too high - triggers on insect movement",
            "Relay not rated for buzzer current - relay burns out",
            "No smoothing - single motion triggers multiple alarms",
            "Buzzer wired directly to Arduino - can damage microcontroller",
            "Missing debouncing logic - noisy unreliable detection"
        ]
    },

    "temperature controlled fan": {
        "type": "IoT",
        "components": [
            {"name": "Arduino Uno or ATmega328", "cost": 500, "purpose": "Main controller"},
            {"name": "LM35 Temperature Sensor", "cost": 100, "purpose": "Measure temperature"},
            {"name": "DC Fan Motor (12V)", "cost": 300, "purpose": "Cool system"},
            {"name": "MOSFET (IRF540N)", "cost": 150, "purpose": "Switch fan power"},
            {"name": "Power Supply (12V, 2A)", "cost": 500, "purpose": "Power fan"},
            {"name": "Diode (1N4007)", "cost": 50, "purpose": "Back-EMF protection"},
            {"name": "LCD Display (16x2)", "cost": 150, "purpose": "Show temperature"},
            {"name": "Push Button", "cost": 50, "purpose": "Set temperature threshold"},
            {"name": "Resistors & Capacitors", "cost": 150, "purpose": "Filtering & stability"},
            {"name": "Heatsink for MOSFET", "cost": 100, "purpose": "Prevent overheating"}
        ],
        "procedure": [
            "Connect LM35 temperature sensor to Arduino analog pin A0",
            "Connect LCD display to digital pins in 4-bit mode",
            "Connect MOSFET gate to PWM pin D3 with 10k pull-down resistor",
            "Connect fan motor drain to 12V supply and source to MOSFET",
            "Add diode in parallel with motor to protect from back-EMF",
            "Upload code to read temperature and control fan speed via PWM",
            "Set temperature threshold using push button (e.g., 30°C to turn on)",
            "Test fan operation at different temperature ranges"
        ],
        "faults": [
            "LM35 output unstable - needs 0.1µF capacitor on output for filtering",
            "MOSFET overheating - requires heatsink or thermal pad",
            "No protection diode - back-EMF spike destroys MOSFET when fan stops",
            "PWM frequency too low - audible fan noise/vibration",
            "Pull-down resistor missing - MOSFET oscillates at startup",
            "Insufficient heat dissipation - MOSFET fails after prolonged use"
        ]
    }
}

# Function to find matching project
def find_project(user_input):
    """
    Find matching project from database by comparing keywords.
    Returns project data with matched project name.
    IMPORTANT: Only use for example projects. For custom input, use generate_custom_project().
    """
    user_input = user_input.lower().strip()
    
    # Exact match first
    if user_input in PROJECT_DATABASE:
        return PROJECT_DATABASE[user_input], user_input
    
    # Partial keyword matching
    for project_name, project_data in PROJECT_DATABASE.items():
        if any(keyword in user_input for keyword in project_name.split()):
            return project_data, project_name
    
    # Check for common keywords in user input
    keywords = {
        "irrigation": "smart irrigation system",
        "watering": "smart irrigation system",
        "bluetooth": "bluetooth controlled car",
        "car": "bluetooth controlled car",
        "weather": "weather station",
        "temperature": "temperature controlled fan",
        "face recognition": "face recognition door lock",
        "door lock": "face recognition door lock",
        "line follower": "line follower robot",
        "motion": "motion sensor security system",
        "security": "motion sensor security system",
        "fan": "temperature controlled fan"
    }
    
    for keyword, project_name in keywords.items():
        if keyword in user_input:
            return PROJECT_DATABASE[project_name], project_name
    
    return None, None

# ==================== DYNAMIC PROJECT GENERATION ====================
def generate_custom_project(user_project_idea):
    """
    Generate project data dynamically based on user's exact input.
    This creates fresh, unique output for ANY project idea.
    """
    project_name = user_project_idea.strip()
    
    # Determine project type based on keywords
    idea_lower = project_name.lower()
    if any(word in idea_lower for word in ['robot', 'car', 'motor', 'movement', 'drone', 'crawler']):
        project_type = "Robotics"
    elif any(word in idea_lower for word in ['iot', 'wifi', 'bluetooth', 'wireless', 'internet', 'smart', 'connected']):
        project_type = "IoT"
    else:
        project_type = "Electronics"
    
    # Generate components based on project description
    components = generate_components_for_project(project_name, project_type)
    
    # Generate procedure steps
    procedure = generate_procedure_for_project(project_name, project_type, components)
    
    # Generate common faults and mistakes
    faults = generate_faults_for_project(project_name, project_type, components)
    
    return {
        'type': project_type,
        'components': components,
        'procedure': procedure,
        'faults': faults
    }

def generate_components_for_project(project_name, project_type):
    """
    Generate a list of components based on the project idea.
    Ensures variety for different projects.
    """
    idea_lower = project_name.lower()
    components = []
    
    # Core controller component
    if 'raspberry' in idea_lower or 'python' in idea_lower:
        components.append({"name": "Raspberry Pi 4 (4GB)", "cost": 4500, "purpose": "Main processor and control unit"})
    elif project_type == "Robotics":
        components.append({"name": "Arduino Microcontroller", "cost": 500, "purpose": "Main controller and logic unit"})
    else:
        components.append({"name": "Arduino UNO/Nano", "cost": 400, "purpose": "Core control unit"})
    
    # Sensor components based on keywords
    if any(word in idea_lower for word in ['temperature', 'heat', 'thermal', 'weather']):
        components.append({"name": "Temperature Sensor (DHT22/LM35)", "cost": 200, "purpose": "Measure temperature"})
    
    if any(word in idea_lower for word in ['motion', 'detect', 'security', 'alarm']):
        components.append({"name": "PIR Motion Sensor", "cost": 250, "purpose": "Detect movement"})
    
    if any(word in idea_lower for word in ['light', 'brightness', 'darkness', 'night']):
        components.append({"name": "Light Sensor (LDR)", "cost": 80, "purpose": "Detect ambient light"})
    
    if any(word in idea_lower for word in ['water', 'moisture', 'rain', 'soil']):
        components.append({"name": "Moisture/Water Sensor", "cost": 150, "purpose": "Detect water or moisture levels"})
    
    if any(word in idea_lower for word in ['sound', 'noise', 'audio', 'voice']):
        components.append({"name": "Microphone/Sound Sensor", "cost": 300, "purpose": "Detect sound levels"})
    
    if any(word in idea_lower for word in ['distance', 'range', 'obstacle', 'ultrasonic']):
        components.append({"name": "Ultrasonic Distance Sensor", "cost": 200, "purpose": "Measure distance to objects"})
    
    # Wireless/Communication
    if any(word in idea_lower for word in ['wifi', 'internet', 'cloud', 'app', 'remote', 'wireless']):
        components.append({"name": "WiFi/Bluetooth Module (ESP8266/HC-05)", "cost": 400, "purpose": "Wireless communication"})
    
    # Output components
    if any(word in idea_lower for word in ['motor', 'movement', 'pump', 'robot', 'car']):
        components.append({"name": "DC Motor (3-6V, 100RPM)", "cost": 300, "purpose": "Mechanical movement/actuation"})
        components.append({"name": "Motor Driver (L298N)", "cost": 250, "purpose": "Control motor speed and direction"})
    
    if any(word in idea_lower for word in ['relay', 'switch', 'control', 'high current']):
        components.append({"name": "Relay Module (5V)", "cost": 150, "purpose": "Switch high current loads"})
    
    if any(word in idea_lower for word in ['alarm', 'sound', 'alert', 'buzzer', 'warning']):
        components.append({"name": "Buzzer (5V/12V)", "cost": 80, "purpose": "Audio alert/notification"})
    
    if any(word in idea_lower for word in ['display', 'screen', 'show', 'lcd']):
        components.append({"name": "LCD/OLED Display (16x2 or 0.96\")", "cost": 250, "purpose": "Display data and status"})
    
    if any(word in idea_lower for word in ['led', 'light', 'indicator']):
        components.append({"name": "LED (Red/Green/Blue) with Resistor", "cost": 50, "purpose": "Status indication"})
    
    # Power and connectivity
    components.append({"name": "Power Supply (5V/12V as needed)", "cost": 600, "purpose": "Main power source"})
    components.append({"name": "Jumper Wires & Connectors", "cost": 150, "purpose": "Circuit connections"})
    components.append({"name": "Breadboard", "cost": 100, "purpose": "Circuit assembly and prototyping"})
    
    # If very few sensors, add generic components
    if len(components) < 8:
        components.append({"name": "Resistors & Capacitors Assortment", "cost": 200, "purpose": "Passive components"})
    
    return components

def generate_procedure_for_project(project_name, project_type, components):
    """Generate step-by-step procedure for building the project."""
    procedure = [
        "Gather all components and verify their working condition",
        "Read datasheets and understand component pin configurations"
    ]
    
    idea_lower = project_name.lower()
    
    # Add sensor-specific steps
    if any('sensor' in str(c).lower() for c in components):
        procedure.append("Connect all sensors to appropriate Arduino/Controller pins")
        procedure.append("Calibrate sensors and verify readings with a test sketch")
    
    # Add motor-specific steps
    if any('motor' in str(c).lower() for c in components):
        procedure.append("Connect DC motors to motor driver module")
        procedure.append("Connect motor driver control pins to microcontroller")
        procedure.append("Test motor movement with control code")
    
    # Add wireless steps
    if any('wifi' in str(c).lower() or 'bluetooth' in str(c).lower() for c in components):
        procedure.append("Configure WiFi/Bluetooth module with appropriate baud rate")
        procedure.append("Test wireless connection with a simple serial communication")
    
    # Add display steps
    if any('display' in str(c).lower() for c in components):
        procedure.append("Connect display module following pin configuration")
        procedure.append("Test display with sample output text")
    
    # Generic steps
    procedure.extend([
        "Write and upload main control code to the microcontroller",
        "Test all components individually before full integration",
        "Perform system integration testing",
        "Debug any issues and optimize performance"
    ])
    
    return procedure[:8]  # Limit to 8 steps

def generate_faults_for_project(project_name, project_type, components):
    """Generate common faults and mistakes for this project."""
    faults = [
        "Missing pull-up/pull-down resistors - sensor readings unstable",
        "Incorrect power supply voltage - components may be damaged or not work"
    ]
    
    idea_lower = project_name.lower()
    
    # Motor-related faults
    if any('motor' in str(c).lower() for c in components):
        faults.extend([
            "Motor driver not connected to separate power supply - voltage drop issues",
            "No protection diode on motor - can destroy microcontroller when motor stops",
            "Motors drawing high current without current limiting - power supply overload"
        ])
    
    # Sensor-related faults
    if any('sensor' in str(c).lower() for c in components):
        faults.extend([
            "Sensor noise due to missing decoupling capacitors",
            "Sensor calibration not done - incorrect readings"
        ])
    
    # Wireless faults
    if any('wifi' in str(c).lower() or 'bluetooth' in str(c).lower() for c in components):
        faults.extend([
            "Wrong voltage for wireless module (3.3V vs 5V) - module damaged",
            "Missing level shifter on RX/TX pins - serial communication fails"
        ])
    
    # Display faults
    if any('display' in str(c).lower() for c in components):
        faults.append("Incorrect pin connections to display - no output or garbled text")
    
    # Generic faults
    faults.extend([
        "Loose connections in breadboard - intermittent failures",
        "Missing common ground connection between components",
        "Code not matching hardware connections - expected behavior not achieved"
    ])
    
    return list(dict.fromkeys(faults))[:6]  # Remove duplicates, limit to 6

# Function to calculate total cost
def calculate_total_cost(components):
    """Calculate total project cost."""
    total = 0
    for component in components:
        quantity = component.get("quantity", 1)
        total += component["cost"] * quantity
    return total

# ==================== NEW FEATURE 1: BLOCK DIAGRAM GENERATOR ====================
def generate_block_diagram(project_type, project_name):
    """
    Generate a simple ASCII block diagram for the project.
    Shows data flow: Sensors → Controller → Output
    """
    if project_type == "IoT":
        return """
        ┌─────────────┐      ┌──────────────┐      ┌─────────────┐
        │   SENSORS   │─────→│  CONTROLLER  │─────→│   OUTPUT    │
        │             │      │              │      │             │
        │ DHT22, PIR, │      │   Arduino/   │      │ LEDs, Relay │
        │ LDR, etc    │      │   ESP8266    │      │ Motors, LCD │
        └─────────────┘      └──────────────┘      └─────────────┘
                                    │
                                    ↓
                            ┌──────────────┐
                            │ POWER SUPPLY │
                            │   5V / 12V   │
                            └──────────────┘
        """
    elif project_type == "Robotics":
        return """
        ┌─────────────┐      ┌──────────────┐      ┌─────────────┐
        │  SENSORS    │─────→│  CONTROLLER  │─────→│   MOTORS    │
        │             │      │              │      │             │
        │ IR, Compass │      │   Arduino    │      │ DC Motors   │
        │ Bluetooth   │      │   UNO        │      │ Servos      │
        └─────────────┘      └──────────────┘      └─────────────┘
                                    │
                                    ↓
                            ┌──────────────┐
                            │   BATTERY    │
                            │   7.4V Li-ion│
                            └──────────────┘
        """
    else:
        return "Block diagram not available for this project type."

# ==================== NEW FEATURE 2: CIRCUIT CONNECTION VIEW ====================
def generate_circuit_connections(components_data, project_name):
    """
    Generate a logical circuit connection map showing which component
    connects to which pin/power rail.
    """
    # Define connections based on common project patterns
    connections = {
        "smart irrigation system": [
            ("Soil Moisture Sensor", "Arduino A0"),
            ("Relay Module Signal", "Arduino D3"),
            ("Relay Module VCC", "5V"),
            ("Relay Module GND", "GND"),
            ("Water Pump", "Relay Output"),
            ("WiFi Module (RX)", "Arduino D1"),
            ("WiFi Module (TX)", "Arduino D0"),
            ("WiFi Module VCC", "3.3V Regulator"),
            ("Power Supply 12V", "Water Pump & Relay"),
            ("Power Supply GND", "Common Ground")
        ],
        "bluetooth controlled car": [
            ("Motor 1", "Motor Driver OUT1/OUT2"),
            ("Motor 2", "Motor Driver OUT3/OUT4"),
            ("Motor Driver IN1", "Arduino D5"),
            ("Motor Driver IN2", "Arduino D6"),
            ("Motor Driver IN3", "Arduino D10"),
            ("Motor Driver IN4", "Arduino D11"),
            ("HC-05 RX", "Arduino TX/D1"),
            ("HC-05 TX", "Arduino RX/D0"),
            ("HC-05 VCC", "5V"),
            ("HC-05 GND", "GND"),
            ("Battery 7.4V", "Motor Driver VIN"),
            ("Battery GND", "Common Ground")
        ],
        "weather station": [
            ("DHT22 Data", "Arduino D4"),
            ("DHT22 VCC", "5V"),
            ("DHT22 GND", "GND"),
            ("BMP280 SDA", "Arduino A4"),
            ("BMP280 SCL", "Arduino A5"),
            ("LDR", "Arduino A1"),
            ("LCD RS", "Arduino D8"),
            ("LCD E", "Arduino D9"),
            ("LCD D4-D7", "Arduino D4-D7"),
            ("SD Card Module CS", "Arduino D10"),
            ("Power Supply", "All VCC Rails")
        ],
        "line follower robot": [
            ("IR Sensor 1", "Arduino A0"),
            ("IR Sensor 2", "Arduino A1"),
            ("IR Sensor 3", "Arduino A2"),
            ("IR Sensor 4", "Arduino A3"),
            ("IR Sensor 5", "Arduino A4"),
            ("Motor Left", "Motor Driver OUT1/OUT2"),
            ("Motor Right", "Motor Driver OUT3/OUT4"),
            ("Motor Driver Enable", "Arduino D9"),
            ("Battery 9V", "Motor Driver + Arduino")
        ],
        "motion sensor security system": [
            ("PIR Sensor Output", "Arduino D2"),
            ("PIR Sensor VCC", "5V"),
            ("Green LED", "Arduino D5 + Resistor"),
            ("Red LED", "Arduino D4 + Resistor"),
            ("Relay Signal", "Arduino D3"),
            ("Relay VCC", "5V"),
            ("Buzzer", "Relay Output"),
            ("Power Supply", "5V")
        ],
        "temperature controlled fan": [
            ("LM35 Output", "Arduino A0"),
            ("MOSFET Gate", "Arduino D3 (PWM)"),
            ("MOSFET Drain", "Fan Motor +"),
            ("MOSFET Source", "GND"),
            ("Protection Diode", "Motor Parallel"),
            ("LCD Display", "Arduino D4-D9"),
            ("Power Supply 12V", "Fan Motor"),
            ("Power Supply 5V", "Arduino")
        ],
        "face recognition door lock": [
            ("Camera Module", "Raspberry Pi CSI Port"),
            ("LCD Touchscreen", "Raspberry Pi HDMI"),
            ("Solenoid Lock Signal", "GPIO 17 via Relay"),
            ("Relay VCC", "5V"),
            ("IR Sensor", "GPIO 27"),
            ("Buzzer", "GPIO 22"),
            ("Power Supply 12V", "Solenoid Lock & Relay"),
            ("Power Supply 5V", "Raspberry Pi & Sensors")
        ]
    }
    
    # Check if custom project (not in predefined database)
    if project_name.lower() not in connections:
        return generate_dynamic_circuit_connections(components_data, project_name)
    
    return connections.get(project_name, [])

def generate_dynamic_circuit_connections(components, project_name):
    """Generate circuit connections dynamically for custom projects."""
    connections = []
    
    # Extract component names for analysis
    component_names = [c['name'] for c in components]
    
    # Start with microcontroller
    for comp in components:
        if 'microcontroller' in comp['name'].lower() or 'arduino' in comp['name'].lower():
            connections.append((comp['name'], "Power Supply 5V"))
            break
    
    # Add sensor connections
    pin_index = 0
    for comp in components:
        comp_lower = comp['name'].lower()
        if 'sensor' in comp_lower:
            if 'temperature' in comp_lower:
                connections.append((comp['name'], f"Arduino A{pin_index}"))
            elif 'motion' in comp_lower:
                connections.append((comp['name'], f"Arduino D{pin_index+2}"))
            elif 'moisture' in comp_lower or 'water' in comp_lower:
                connections.append((comp['name'], f"Arduino A{pin_index}"))
            else:
                connections.append((comp['name'], f"Arduino D{pin_index+2}"))
            pin_index += 1
    
    # Add motor connections
    for comp in components:
        if 'motor' in comp['name'].lower():
            connections.append((comp['name'], "Motor Driver Output"))
    
    # Add display connections
    for comp in components:
        if 'display' in comp['name'].lower():
            connections.append((comp['name'], "Arduino D4-D9 (4-bit mode)"))
    
    # Add wireless module connections
    for comp in components:
        if 'wifi' in comp['name'].lower() or 'bluetooth' in comp['name'].lower():
            connections.append((comp['name'] + " (RX)", "Arduino TX/D1"))
            connections.append((comp['name'] + " (TX)", "Arduino RX/D0"))
    
    # Add power supply at the end
    connections.append(("Power Supply", "Common VCC/GND Rails"))
    
    return connections

# ==================== NEW FEATURE 3: DIFFICULTY CLASSIFIER ====================
def classify_difficulty(project_type, components_count, has_wireless=False, has_motors=False):
    """
    Classify project difficulty based on:
    - Component count
    - Communication modules (WiFi, Bluetooth)
    - Motors or advanced components
    - Project type
    """
    score = 0
    
    # Base points from component count
    if components_count <= 5:
        score += 1
    elif components_count <= 8:
        score += 2
    else:
        score += 3
    
    # Add points for complex features
    if has_wireless:
        score += 2
    if has_motors:
        score += 1
    
    # Robotics projects are inherently more complex
    if project_type == "Robotics":
        score += 1
    
    # Classify based on total score
    if score <= 2:
        return "Beginner"
    elif score <= 4:
        return "Intermediate"
    else:
        return "Advanced"

# ==================== NEW FEATURE 4: ALTERNATIVE COMPONENTS ====================
def get_alternative_components(project_name):
    """
    Provide alternative component suggestions for key components.
    Now handles custom projects dynamically.
    """
    alternatives = {
        "smart irrigation system": {
            "Arduino Microcontroller": ["Arduino Nano", "ESP32 with WiFi"],
            "Soil Moisture Sensor": ["Capacitive Moisture Sensor", "Soil Hygrometer"],
            "WiFi Module (ESP8266)": ["NRF24L01", "4G/LTE Module"],
            "Relay Module (2-channel)": ["MOSFET Relay", "Solid State Relay"]
        },
        "bluetooth controlled car": {
            "Arduino Uno Microcontroller": ["Arduino Nano", "STM32 Microcontroller"],
            "Bluetooth Module (HC-05)": ["HC-06", "HM-10 (BLE)"],
            "DC Motor (3-6V, 100RPM)": ["Geared Motor 12RPM", "Servo Motor"],
            "Motor Driver Module (L298N)": ["DRV8833", "L9110S Driver"]
        },
        "weather station": {
            "Arduino or ESP8266": ["Arduino Mega", "STM32 Nucleo"],
            "DHT22 Temperature/Humidity Sensor": ["DHT11", "AM2302"],
            "BMP280 Pressure Sensor": ["BME280 (with humidity)", "MPL3115A2"]
        },
        "line follower robot": {
            "Arduino Uno": ["Arduino Nano", "Pro Mini"],
            "IR Sensor Module (5-pair)": ["Analog IR Sensors", "Digital IR Sensors"],
            "Motor Driver Module (L298N)": ["TB6612 Dual Motor Driver"]
        },
        "motion sensor security system": {
            "Arduino Uno": ["Arduino Nano", "ATTINY85"],
            "PIR Motion Sensor (HC-SR501)": ["AM312 Mini PIR", "Pyroelectric Sensor"],
            "Buzzer (12V)": ["5V Piezo Buzzer", "10V Electromagnetic Buzzer"]
        },
        "temperature controlled fan": {
            "Arduino Uno": ["Arduino Nano", "Arduino Pro Mini"],
            "LM35 Temperature Sensor": ["DS18B20", "DHT22"],
            "MOSFET (IRF540N)": ["IRFZ44N", "IRLZ44N"]
        },
        "face recognition door lock": {
            "Raspberry Pi 4": ["Jetson Nano", "Raspberry Pi 5"],
            "Camera Module (5MP)": ["RPi High Quality Camera", "USB Webcam"],
            "Electric Solenoid Lock": ["Electromagnetic Lock", "Smart Lock Module"]
        }
    }
    
    # Check if custom project (not in the database)
    if project_name.lower() not in alternatives:
        # Generate dynamic alternatives for custom projects
        return generate_dynamic_alternatives(project_name)
    
    return alternatives.get(project_name, {})

def generate_dynamic_alternatives(project_name):
    """Generate alternative components for custom projects."""
    alternatives = {}
    
    # Generic alternatives that work for most projects
    alternatives["Microcontroller"] = ["Arduino Nano", "ESP32", "STM32 Nucleo"]
    alternatives["Power Supply"] = ["Rechargeable Battery", "Solar Panel + Regulator", "USB Power Bank"]
    
    idea_lower = project_name.lower()
    
    if any(word in idea_lower for word in ['wifi', 'bluetooth', 'wireless']):
        alternatives["WiFi/Bluetooth Module"] = ["ESP8266", "HC-05/HC-06", "WiFi Shield"]
    
    if any(word in idea_lower for word in ['motor', 'movement', 'pump']):
        alternatives["Motor"] = ["Servo Motor", "Stepper Motor", "Brushless Motor"]
        alternatives["Motor Driver"] = ["L9110S", "DRV8833", "TB6612"]
    
    if any(word in idea_lower for word in ['display', 'screen', 'lcd']):
        alternatives["Display"] = ["OLED Display", "TFT LCD", "E-ink Display"]
    
    if any(word in idea_lower for word in ['temperature', 'sensor']):
        alternatives["Temperature Sensor"] = ["DS18B20", "DHT11", "Thermocouple"]
    
    if any(word in idea_lower for word in ['light', 'brightness']):
        alternatives["Light Sensor"] = ["Photo Resistor (LDR)", "Photodiode", "Light-to-Voltage Converter"]
    
    return alternatives

# ==================== NEW FEATURE 5: PCB READINESS CHECK ====================
def check_pcb_readiness(components_data, project_type):
    """
    Check if the design is ready for PCB manufacturing.
    Returns readiness status and missing items.
    """
    component_names = [c['name'].lower() for c in components_data]
    
    # Define requirements for PCB readiness
    pcb_requirements = {
        "voltage_regulator": any('regulator' in name or '3.3v' in name or '5v' in name for name in component_names),
        "decoupling_capacitors": any('capacitor' in name or 'decoupling' in name for name in component_names),
        "protection_diode": any('diode' in name or 'protection' in name for name in component_names),
        "pull_up_resistors": any('resistor' in name or 'pull' in name for name in component_names),
        "gnd_plane": True,  # Assumed if designing for PCB
        "proper_power_supply": any('power supply' in name for name in component_names)
    }
    
    # Check missing items
    missing_items = []
    for requirement, is_present in pcb_requirements.items():
        if not is_present:
            missing_items.append(requirement.replace('_', ' ').title())
    
    # Determine readiness
    is_ready = len(missing_items) == 0
    
    return {
        "ready": is_ready,
        "missing_items": missing_items,
        "coverage_percentage": int((len(pcb_requirements) - len(missing_items)) / len(pcb_requirements) * 100)
    }


# ==================== ENGINEERING ANALYSIS: SEMICONDUCTOR DESIGN ASSISTANT ====================
def perform_engineering_analysis(user_input: str) -> dict:
    """Generate structured engineering analysis for arbitrary project ideas.

    Returns a dictionary with the required sections for the upgraded
    "ELECTRONIC SYSTEM ARCHITECTURE" assistant. This keeps beginner readability
    while providing industry-relevant depth.
    """
    ui = user_input.strip().lower()

    # Identify flags
    has_camera = any(k in ui for k in ['camera', 'vision', 'image', 'face'])
    has_sensor = any(k in ui for k in ['sensor', 'sensing', 'temperature', 'moisture', 'pressure', 'gas'])
    has_wireless = any(k in ui for k in ['wifi', 'bluetooth', 'ble', 'lora', 'zigbee', 'nbiot'])
    has_motor = any(k in ui for k in ['motor', 'actuator', 'servo', 'stepper'])
    has_rf = any(k in ui for k in ['rf', 'antenna', 'radio', 'nfc'])
    has_highspeed = any(k in ui for k in ['high speed', 'adc', 'dac', 'fpga', 'gigabit'])
    needs_image_proc = has_camera or 'recognition' in ui or 'vision' in ui

    # 1. Technical Understanding
    technical_understanding = (
        f"The system described as '{user_input}' is interpreted as an electronic system whose purpose is to "
        "acquire real-world signals, perform processing/control, and deliver actionable outputs or telemetry."
    )

    # 2. Functional System Architecture (block-level)
    functional_system_architecture = [
        {'block': 'Sensing / Input Acquisition', 'description': 'Sensors and interfaces that capture analog/digital signals.'},
        {'block': 'Signal Conditioning', 'description': 'Amplification, filtering, isolation, and ADC front-ends.'},
        {'block': 'Processing / Control', 'description': 'Microcontroller, SoC, FPGA or ASIC performing logic, control and DSP.'},
        {'block': 'Communication Interface', 'description': 'Local and remote connectivity: UART, SPI, I2C, Ethernet, WiFi, BLE.'},
        {'block': 'Power Management', 'description': 'Battery management, regulation, sequencing and protection.'},
        {'block': 'Output / Actuation', 'description': 'Actuators, relays, indicators, or external system interfaces.'}
    ]
    if needs_image_proc:
        functional_system_architecture.append({'block': 'Image Processing Accelerator', 'description': 'NPU or FPGA-based accelerator for vision workloads.'})
    if has_highspeed:
        functional_system_architecture.append({'block': 'High-speed IO / ADC/DAC', 'description': 'High-bandwidth converters and SERDES where required.'})

    # 3. Recommended Components with engineering justification
    recommended_components = []
    if has_highspeed or needs_image_proc:
        recommended_components.append({'component': 'SoC / FPGA', 'justification': 'Provides hardware acceleration, low-latency interfaces and scalable performance for signal-heavy tasks.'})
    else:
        recommended_components.append({'component': 'Industrial MCU (e.g., STM32, NXP)', 'justification': 'Reliable peripherals, low power and proven ecosystem for prototypes and production.'})
    if has_camera:
        recommended_components.append({'component': 'MIPI CMOS Camera Sensor', 'justification': 'High sensitivity and resolution; choose sensor based on frame-rate and light conditions.'})
    if has_sensor and not has_camera:
        recommended_components.append({'component': 'Industrial-grade Sensors', 'justification': 'Choose based on accuracy, range and environmental tolerance (IP rating if needed).'})
    if has_wireless:
        recommended_components.append({'component': 'Certified Wireless Module (WiFi/BT/LoRa)', 'justification': 'Reduces RF certification burden and provides robust connectivity.'})
    recommended_components.append({'component': 'PMIC / Power Regulators', 'justification': 'Provide multiple rails, sequencing and battery management for reliable operation.'})
    recommended_components.append({'component': 'Protection (TVS, fuses, ESD)', 'justification': 'Essential for product reliability, especially in industrial environments.'})

    # 4. Power design strategy
    power_design_strategy = {
        'supply_choice': 'Battery for mobile deployments; regulated DC supply for fixed installations',
        'regulation': 'Use synchronous buck converters for main rails and LDOs for sensitive analog references',
        'efficiency': 'Enable low-power modes, use power gating and proper switching frequency to balance EMI and efficiency'
    }

    # 5. Design constraints analysis
    design_constraints = {
        'power_efficiency': 'Optimize converters and firmware sleep cycles; consider energy harvesting for long-life nodes',
        'thermal_behavior': 'Estimate power dissipation of SoC/PMIC and provide thermal vias and heat spreader where required',
        'size_optimization': 'Use multi-layer PCBs, SMD components and rigid-flex when needed for space-constrained designs',
        'reliability': 'Use watchdogs, brown-out detection, conformal coating for harsh environments',
        'scalability': 'Design modularly with standardized connectors and well-defined interfaces for scaling to production'
    }

    # 6. Manufacturability and industry insight
    manufacturability = {
        'recommended_pcb_layers': 4 if (has_highspeed or needs_image_proc or has_rf) else 2,
        'assembly_complexity': 'SMT with selective THT for power components; consider panelization for automated assembly',
        'production_feasibility': 'Prototype with small-batch assembly; use contract manufacturers for volume',
        'testing_considerations': 'Include test points, JTAG, boundary-scan and automated functional tests',
        'asic_potential': 'Evaluate ASIC/SoC integration after stable feature set and sufficient volumes to reduce BOM and power'
    }

    # 7. Intelligent risk and error detection
    risks = []
    if has_motor:
        risks.append('Motor-driven loads require separate power domains, flyback diodes and EMI mitigation')
    if has_camera and not has_highspeed:
        risks.append('Camera/image processing may exceed MCU capability; use accelerator or SoC')
    if has_wireless:
        risks.append('RF layout and antenna clearance critical; certification costs should be budgeted')

    # 8. Step-by-step engineering implementation plan
    implementation_plan = [
        'Capture functional and performance requirements',
        'Create block-level architecture and select candidate components',
        'Build rapid prototype with off-the-shelf modules',
        'Develop schematic and PCB with DFT and thermal considerations',
        'Prototype PCB assembly and functional verification',
        'Iterate firmware/hardware, conduct reliability and compliance testing',
        'Prepare documentation and scale to production with contract manufacturers'
    ]

    # 9. Optimization opportunities
    optimizations = [
        'Use power gating and dynamic voltage-frequency scaling (DVFS)',
        'Move from discrete components to integrated modules or custom ASIC for volume',
        'Use multi-layer PCB to shorten critical traces and reduce EMI'
    ]

    # 10. Real-world application domains
    real_world_applications = []
    if 'security' in ui or 'surveillance' in ui:
        real_world_applications.append('Physical security and surveillance')
    if 'agri' in ui or 'irrig' in ui:
        real_world_applications.append('Precision agriculture and environmental monitoring')
    if 'medical' in ui:
        real_world_applications.append('Medical instrumentation (requires regulatory compliance)')
    if not real_world_applications:
        real_world_applications.append('General embedded systems and industrial IoT')

    # 11. Technology learning resources
    learning_resources = [
        'IEEE Xplore - research papers',
        'Manufacturer application notes (ST, TI, Analog Devices, NXP)',
        'Altium & KiCad PCB design tutorials',
        'FreeRTOS and Zephyr documentation for embedded software'
    ]

    return {
        'technical_understanding': technical_understanding,
        'functional_system_architecture': functional_system_architecture,
        'recommended_components': recommended_components,
        'power_design_strategy': power_design_strategy,
        'design_constraints': design_constraints,
        'manufacturability': manufacturability,
        'risks': risks,
        'implementation_plan': implementation_plan,
        'optimization_opportunities': optimizations,
        'real_world_applications': real_world_applications,
        'learning_resources': learning_resources
    }

# Route for homepage
@app.route('/')
def home():
    """Render the main page."""
    try:
        # Provide a cache-busting version for static assets so browsers load newest files
        static_version = os.environ.get('STATIC_VERSION') or str(int(time.time()))
        return render_template('index.html', static_version=static_version)
    except Exception as e:
        print(f"Error loading template: {e}")
        return f"<h1>Error loading page</h1><p>{str(e)}</p>", 500

# Route for project analysis API
@app.route('/analyze', methods=['POST'])
def analyze_project():
    """
    Analyze user input using Hugging Face AI and return structured engineering analysis.
    Integrates AI-powered insights with existing system features.
    """
    data = request.json
    userProjectIdea = data.get('project', '').strip()
    
    # NO VALIDATION - Accept any non-empty input
    if not userProjectIdea:
        return jsonify({
            'success': False,
            'message': 'Project description required'
        }), 400
    
    # ========== HUGGING FACE AI ANALYSIS ==========
    # Call HF API for industrial engineering insights
    hf_result = analyze_project_with_ai(userProjectIdea)
    
    # Even if HF fails, fallback analysis ensures success
    if not hf_result['success'] and not hf_result.get('fallback_used'):
        # Only return error if no fallback is available
        return jsonify({
            'success': False,
            'message': 'Analysis unavailable. Please retry.',
            'ai_analysis_available': False
        }), 503
    
    # Parse AI response (could be from HF or fallback)
    ai_analysis = hf_result['analysis']
    fallback_mode = hf_result.get('fallback_used', False)
    
    # ========== TRADITIONAL SYSTEM FEATURES (Keep existing functionality) ==========
    # For backward compatibility and UI consistency, generate traditional components
    project_name = userProjectIdea
    project_data = generate_custom_project(userProjectIdea)
    
    # ======== COST ESTIMATION: unified industrial-grade pricing ========
    # Determine project class (unchanged logic)
    idea_l = userProjectIdea.lower()
    hobby_keywords = ['student', 'hobby', 'school', 'university', 'beginner', 'learning', 'education']
    prototype_keywords = ['prototype', 'poc', 'proof-of-concept', 'proof of concept', 'development']
    industrial_keywords = ['industrial', 'manufacturing', 'factory', 'automotive', 'robotics', 'infrastructure', 'grid', 'monitoring']
    semi_keywords = ['semiconductor', 'aerospace', 'satellite', 'wafer', 'chip', 'avionics']

    project_class = 'Professional Prototype'
    if any(k in idea_l for k in hobby_keywords):
        project_class = 'Student / Hobby'
    elif any(k in idea_l for k in semi_keywords):
        project_class = 'Semiconductor / Aerospace'
    elif any(k in idea_l for k in industrial_keywords):
        project_class = 'Industrial System'
    elif any(k in idea_l for k in prototype_keywords):
        project_class = 'Professional Prototype'

    # Pricing multipliers to convert hobby BOM to industrial-grade pricing
    multipliers = {
        'Student / Hobby': 1,
        'Professional Prototype': 8,
        'Industrial System': 80,
        'Semiconductor / Aerospace': 800
    }

    multiplier = multipliers.get(project_class, 8)

    # Reprice components using multiplier and include quantity
    priced_components = []
    component_cost_total = 0
    for comp in project_data['components']:
        quantity = int(comp.get('quantity', 1))
        base = int(comp.get('cost', 0))
        unit_price = max(int(base * multiplier), 50)
        line_total = unit_price * quantity
        component_cost_total += line_total
        priced_components.append({
            'name': comp['name'],
            'purpose': comp.get('purpose', ''),
            'unit_price': unit_price,
            'quantity': quantity,
            'line_total': line_total
        })

    # Fees and margins based on project class
    fees_pct = {
        'Student / Hobby': {'manufacturing': 0.05, 'compliance': 0.02, 'deployment': 0.05, 'supply_chain': 0.05},
        'Professional Prototype': {'manufacturing': 0.15, 'compliance': 0.05, 'deployment': 0.1, 'supply_chain': 0.12},
        'Industrial System': {'manufacturing': 0.30, 'compliance': 0.15, 'deployment': 0.25, 'supply_chain': 0.20},
        'Semiconductor / Aerospace': {'manufacturing': 0.50, 'compliance': 0.25, 'deployment': 0.40, 'supply_chain': 0.35}
    }

    pct = fees_pct.get(project_class)
    manufacturing_fee = int(component_cost_total * pct['manufacturing'])
    compliance_fee = int(component_cost_total * pct['compliance'])
    deployment_fee = int(component_cost_total * pct['deployment'])
    supply_chain_fee = int(component_cost_total * pct['supply_chain'])

    total_project_cost = int(component_cost_total + manufacturing_fee + compliance_fee + deployment_fee + supply_chain_fee)

    # Format component list for frontend table (ensure same data used everywhere)
    # Provide numeric `cost`/`total` fields for the frontend calculations and
    # keep human-readable formatting when needed on the client side.
    formatted_components = []
    for pc in priced_components:
        formatted_components.append({
            'name': pc['name'],
            'purpose': pc['purpose'],
            'cost': int(pc['unit_price']),
            'quantity': int(pc['quantity']),
            'total': int(pc['line_total'])
        })
    
    # ============ ADDITIONAL SYSTEM FEATURES ============
    # Feature 1: Block Diagram
    block_diagram = generate_block_diagram(project_data['type'], project_name)
    
    # Feature 2: Circuit Connections
    circuit_connections = generate_circuit_connections(project_data['components'], project_name)
    
    # Feature 3: Difficulty Classification
    has_wireless = any('wifi' in c['name'].lower() or 'bluetooth' in c['name'].lower() 
                      for c in project_data['components'])
    has_motors = any('motor' in c['name'].lower() or 'servo' in c['name'].lower() 
                    for c in project_data['components'])
    difficulty = classify_difficulty(project_data['type'], len(project_data['components']), 
                                   has_wireless, has_motors)
    
    # Feature 4: Alternative Components
    alternatives = get_alternative_components(project_name)
    
    # Feature 5: PCB Readiness Check
    pcb_status = check_pcb_readiness(project_data['components'], project_data['type'])
    
    # ENGINEERING ANALYSIS: Semiconductor/Systems-focused structured reasoning
    engineering_analysis = perform_engineering_analysis(userProjectIdea)
    
    # ESTIMATED RANGE (class-based guidance) — keep computed total as authoritative
    if project_class == 'Student / Hobby':
        est_min_val = 1_000
        est_max_val = 50_000
        est_label = 'Student / Hobby'
        justification = 'Typical student/hobby projects cost between ₹1K–₹50K; this includes hobby components and modest prototyping.'
    elif project_class == 'Professional Prototype':
        est_min_val = 50_000
        est_max_val = 1_000_000
        est_label = 'Professional Prototype'
        justification = 'Professional prototype projects typically range ₹50K–₹10L covering engineering time, small-batch assembly and integration.'
    elif project_class == 'Industrial System':
        est_min_val = 1_000_000
        est_max_val = 500_000_000
        est_label = 'Industrial System'
        justification = 'Industrial systems include industrial-grade components, certifications, testing, deployment and therefore scale from ₹10L up to large capital expenditures.'
    else:  # Semiconductor / Aerospace
        est_min_val = 500_000_000
        est_max_val = None
        est_label = 'Semiconductor / Aerospace'
        justification = 'Semiconductor and aerospace systems require extensive certification, custom ASICs, and system integration—costs typically exceed ₹50Cr.'

    estimated_system_cost = {
        'class': est_label,
        'estimated_min': f"₹{est_min_val}",
        'estimated_max': (f"₹{est_max_val}" if est_max_val else '₹500,000,000+'),
        'justification': justification,
        'computed_total': f"₹{total_project_cost}",
        'scale': project_class,
        'breakdown': {
            'component_cost_total': f"₹{int(component_cost_total)}",
            'manufacturing_fee': f"₹{manufacturing_fee}",
            'compliance_fee': f"₹{compliance_fee}",
            'deployment_fee': f"₹{deployment_fee}",
            'supply_chain_fee': f"₹{supply_chain_fee}"
        }
    }
    
    # Format AI analysis for frontend display
    ai_formatted = format_analysis_for_display(ai_analysis)
    
    # Prepare a textual analysis string for legacy frontend code that expects
    # a top-level `analysis` string. Use AI raw text if available, otherwise
    # fall back to a joined summary of formatted sections.
    if isinstance(ai_formatted, str):
        analysis_text = ai_formatted
    else:
        analysis_text = ai_analysis.get('raw_text', '') if isinstance(ai_analysis, dict) else str(ai_formatted)

    # Convert circuit connections into a simple pin-config string for the
    # frontend (the JS expects `pin_config`).
    pin_config = ''
    try:
        if isinstance(circuit_connections, list):
            pin_config = '\n'.join([f"{a} -> {b}" for (a, b) in circuit_connections])
    except Exception:
        pin_config = ''

    # Prepare comprehensive response combining AI insights and traditional features
    # CRITICAL: Map all 8 AI sections to response
    response = {
        'analysis': analysis_text,
        'success': True,
        'project_name': project_name.title(),
        'project_type': project_data['type'],
        'components': formatted_components,
        'components_count': len(formatted_components),
        'total_cost': f"₹{total_project_cost}",
        'total_cost_raw': total_project_cost,
        'procedure': project_data['procedure'],
        'procedure_count': len(project_data['procedure']),
        'faults': project_data['faults'],
        'faults_count': len(project_data['faults']),
        
        # TRADITIONAL FEATURES
        'block_diagram': block_diagram,
        'circuit_connections': circuit_connections,
        'difficulty': difficulty,
        'alternatives': alternatives,
        'pcb_status': pcb_status,
        'engineering_analysis': engineering_analysis,
        'system_scale': estimated_system_cost['scale'],
        'estimated_system_cost': estimated_system_cost,
        
        # ===== AI-POWERED INSIGHTS: 8 INDUSTRIAL SECTIONS =====
        'ai_powered': True,
        'ai_analysis': ai_formatted,
        'ai_raw_response': ai_analysis.get('raw_text', ''),
        'pin_config': pin_config,
        
        # SECTION 1: System Architecture
        'ai_system_architecture': ai_analysis.get('1_system_architecture', '') or 
                                 ai_analysis.get('system_architecture', '') or 
                                 'System architecture optimized for industrial deployment with modular design.',
        
        # SECTION 2: Industrial Cost Estimation
        'ai_cost_analysis': ai_analysis.get('2_industrial_cost', '') or 
                           ai_analysis.get('cost_estimation', '') or 
                           f'Estimated project cost: {estimated_system_cost["computed_total"]}',
        
        # SECTION 3: Component Recommendations
        'ai_components': ai_analysis.get('3_components', '') or 
                        ai_analysis.get('component_recommendations', '') or 
                        f'{len(formatted_components)} industrial-grade components selected',
        
        # SECTION 4: Manufacturing & Implementation
        'ai_manufacturing': ai_analysis.get('4_manufacturing', '') or 
                           ai_analysis.get('manufacturing', '') or 
                           'System designed for standard industrial manufacturing with quality control measures.',
        
        # SECTION 5: Risk & Reliability Analysis
        'ai_risks': ai_analysis.get('5_risks', '') or 
                   ai_analysis.get('risk_analysis', '') or 
                   'Standard industrial safety precautions recommended. See faults section for detailed risk mitigation.',
        
        # SECTION 6: Circuit Diagram Description
        'ai_circuit_diagram': ai_analysis.get('6_circuit', '') or 
                             block_diagram or 
                             'Circuit architecture follows industrial standards with redundancy and protection.',
        
        # SECTION 7: PCB Inspection Criteria
        'ai_pcb_inspection': ai_analysis.get('7_pcb', '') or 
                            'PCB inspection: verify component placement, trace integrity, and connection continuity.',
        
        # SECTION 8: Optimization Suggestions
        'ai_optimization': ai_analysis.get('8_optimization', '') or 
                          'Cost optimization: consider higher volume procurement. Reliability: add redundant sensing. Performance: upgrade to faster microcontroller.'
    }
    
    return jsonify(response), 200


# Route for getting example projects
@app.route('/examples', methods=['GET'])
def get_examples():
    """Return list of available example projects."""
    # Provide curated industrial examples only (single selector)
    examples = [
        'Satellite Onboard Health Monitoring System',
        'Autonomous Industrial Inspection Robot',
        'Semiconductor Wafer Defect Detection System',
        'Smart Power Grid Fault Detection Network',
        'AI-Based EV Battery Management System'
    ]
    return jsonify({
        'success': True,
        'examples': examples,
        'count': len(examples)
    }), 200

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'message': 'Page not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'success': False, 'message': 'Server error occurred'}), 500

# Main execution
if __name__ == '__main__':
    import os
    print("=" * 60)
    print("ELECTRONIC SYSTEM ARCHITECTURE — Industrial Electronic Design Intelligence Platform")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("\nAvailable projects:")
    for i, project in enumerate(PROJECT_DATABASE.keys(), 1):
        print(f"  {i}. {project.title()}")
    print("\n" + "=" * 60)
    print("\nChecking file structure...")
    print(f"Current directory: {os.getcwd()}")
    print(f"Templates folder exists: {os.path.exists('templates')}")
    print(f"Static folder exists: {os.path.exists('static')}")
    print(f"index.html exists: {os.path.exists('templates/index.html')}")
    print("=" * 60 + "\n")
    
    # Run Flask app
    try:
        app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
    except Exception as e:
        print(f"Error starting Flask: {e}")
        print("\nTrying alternative port 5001...")
        app.run(debug=True, host='127.0.0.1', port=5001, use_reloader=False)
