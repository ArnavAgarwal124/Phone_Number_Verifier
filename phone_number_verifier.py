import tkinter as tk
from tkinter import messagebox
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import pytz
from datetime import datetime

def validate_phone_number(phone_number):
    try:
        parsed_number = phonenumbers.parse(phone_number, None)
        return phonenumbers.is_valid_number(parsed_number)
    except phonenumbers.NumberParseException:
        return False

def get_country_info(phone_number):
    parsed_number = phonenumbers.parse(phone_number, None)
    country = geocoder.description_for_number(parsed_number, "en")
    return country

def get_carrier_info(phone_number):
    parsed_number = phonenumbers.parse(phone_number, None)
    carrier_info = carrier.name_for_number(parsed_number, "en")
    return carrier_info

def get_time_zone(phone_number):
    parsed_number = phonenumbers.parse(phone_number, None)
    time_zones = timezone.time_zones_for_number(parsed_number)
    return time_zones

def get_local_time(phone_number):
    parsed_number = phonenumbers.parse(phone_number, None)
    time_zones = timezone.time_zones_for_number(parsed_number)
    if time_zones:
        country_time_zone = time_zones[0]
        local_time = datetime.now(pytz.timezone(country_time_zone))
        return local_time.strftime('%Y-%m-%d %H:%M:%S %Z')
    else:
        return "Time zone information not available."

def verify_phone_number():
    phone_number = phone_entry.get()
    
    if validate_phone_number(phone_number):
        country = get_country_info(phone_number)
        carrier_info = get_carrier_info(phone_number)
        time_zone = get_time_zone(phone_number)
        local_time = get_local_time(phone_number)
        
        result_text.set(f"Phone number is valid.\nCountry: {country}\nCarrier: {carrier_info}\nTime Zone: {time_zone}\nLocal Time: {local_time}")
    else:
        result_text.set("Invalid phone number.")

# Create the GUI window
root = tk.Tk()
root.title("Phone Number Verifier")

# Create and place widgets in the GUI
phone_label = tk.Label(root, text="Enter a phone number (including country code):")
phone_label.pack()

phone_entry = tk.Entry(root)
phone_entry.pack()

verify_button = tk.Button(root, text="Verify", command=verify_phone_number)
verify_button.pack()

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, wraplength=300)
result_label.pack()

# Start the GUI event loop
root.mainloop()