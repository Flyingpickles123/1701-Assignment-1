# Felix Lee
# 1701
# Assignment 1 Part 2 main.py

import calc
import math

#inputs and Constants

#Define required constants 
earth_radius: float = 6371.0087714 #source: IUGG/Wikipedia
full_fare: float = 3.70    #source: Calgary Transit 2024 Fare

#Destination Coordinates 
destination_latitude: float = 51.1376194
destination_longitude: float = 114.13369889

#Standard ASCII characters for output display
degree_symbol = ' deg'
minute_symbol = ' min' 
second_symbol = ' sec'

#User Input

print("Welcome to the Transit Fare Reducer App.")
print("The destination is MRU's Homage statue")
print("Please enter your starting location's DMS coordinates (enter positive numbers only):")

#Origin Latitude (phi_A)
start_lat_degrees: int = int(input(f"What is the latitude's degrees? ")) 
start_lat_minutes: int = int(input(f"What is the latitude's minutes? ")) 
start_lat_seconds: float = float(input(f"What is the latitude's seconds (precise to 3 decimal places)? ")) 

#Origin Longitude (lambda_A)
start_longitude_degrees: int = int(input(f"What is the longitude's degrees? ")) 
start_longitude_minutes: int = int(input(f"What is the longitude's minutes? ")) 
start_longitude_seconds: float = float(input(f"What is the longitude's seconds (precise to 3 decimal places)? ")) 

#Conversions and Calculations

#DMS to Decimal Degrees Conversion
latitude_decimal: float = calc.dms_to_dd(start_lat_degrees, start_lat_minutes, start_lat_seconds) 
longitude_decimal: float = calc.dms_to_dd(start_longitude_degrees, start_longitude_minutes, start_longitude_seconds) 

#Decimal Degrees to Radians Conversion 
origin_latitude_rad: float = calc.dd_to_rad(latitude_decimal)
destination_latitude_rad: float = calc.dd_to_rad(destination_latitude) 
origin_longitude_rad: float = calc.dd_to_rad(longitude_decimal) 
destination_longitude_rad: float = calc.dd_to_rad(destination_longitude) 

#Haversine Distance Calculation 
geodesic_distance_km: float = calc.calculate_distance(
    origin_latitude_rad, origin_longitude_rad, 
    destination_latitude_rad, destination_longitude_rad, 
    earth_radius)

rounded_geodesic_distance_km: float = round(geodesic_distance_km, 1)
#Fare Reduction Calculation3
final_fare: float = calc.calculate_fare(geodesic_distance_km, full_fare)
#Output
origin_dms_string = (
    f"{start_lat_degrees}{degree_symbol} {start_lat_minutes}{minute_symbol} {start_lat_seconds}{second_symbol} North, "
    f"{start_longitude_degrees}{degree_symbol} {start_longitude_minutes}{minute_symbol} {start_longitude_seconds}{second_symbol} West")

true_final_fare = f"${final_fare:.2f}"
print("-------------------------------------------")
print("TRANSIT FARE REDUCTION RESULT")
print(
    f"Travelling from user's starting location ({origin_dms_string})\n"
    f"to the Homage statue on MRU campus, the distance is approximately {rounded_geodesic_distance_km} km.")
print(f"\nTheir fare would be reduced to {true_final_fare}.")
print("-------------------------------------------")