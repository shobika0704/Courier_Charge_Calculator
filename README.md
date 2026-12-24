# COURIER CHARGE CALCULATOR

## Roll Number
RA2531005050045

## Problem Statement
To develop a Python-based courier charge calculator that calculates delivery charges based on parcel weight, distance and service type. The program also manages courier tracking status.

## List of Features

### Core Features
1. Calculate courier charges based on weight and distance.
2. Provide Standard and Express delivery services.
3. Generate and check tracking status.

### Original Features
1. Update delivery status.
2. Delivery Date Estimator (Standard: 5 days, Express: 2 days).

## How to Run
1. Open the project folder in VS Code.
2. Open `main.py`.
3. Click the Run Python File button.
4. Follow the menu instructions.

## Sample Input and Output

### Sample Input
Enter your choice: 1
Enter weight: 2
Enter distance: 100
Enter service: standard

### Sample Output
Total Charge: Rs. 150.0
Your Tracking ID: CR1001
Service: Standard

### Tracking Status Output
Enter your choice: 2
Enter Tracking ID: CR1001
Status: Booked

## Concepts Used

### 1. String
Used string methods such as `lower()`, `upper()`, `strip()` and `title()`, `str()`.

### 2. List
The `bookings` list stores courier booking details.

### 3. Tuple
Tuples store the courier service rates.

### 4. Dictionary
The `service_rates` dictionary stores service charges, and `tracking_status` stores tracking details.

### 5. Set
The `tracking_ids` set stores unique tracking IDs.
