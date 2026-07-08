"""
Project Configuration

PaymentPulse
"""

NUM_TRANSACTIONS = 50000

START_DATE = "2026-05-01"

END_DATE = "2026-05-30"

BANKS = {
    "SBI": 0.985,
    "HDFC": 0.989,
    "ICICI": 0.988,
    "Axis": 0.982,
    "Kotak": 0.980,
    "PNB": 0.972,
    "Bank of Baroda": 0.974,
    "Canara": 0.976,
}

MERCHANT_CATEGORIES = [
    "Grocery",
    "Food Delivery",
    "Shopping",
    "Fuel",
    "Utilities",
    "Travel",
    "Entertainment",
    "Pharmacy",
]

DEVICE_TYPES = [
    "Android",
    "iOS",
]

NETWORK_TYPES = [
    "WiFi",
    "4G",
    "5G",
]

CITIES = [
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Pune",
    "Chennai",
    "Kolkata",
    "Ahmedabad",
]

FAILURE_REASONS = [
    "Bank Timeout",
    "Technical Error",
    "Authentication Failed",
    "Insufficient Balance",
    "User Cancelled",
    "NPCI Timeout",
]

APP_VERSIONS = [
    "4.8.0",
    "4.8.1",
    "4.9.0",
    "5.0.0",
]