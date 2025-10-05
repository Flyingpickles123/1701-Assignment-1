# Felix Lee
# 1701
# Assignment 1 Part 2 Calculations (calc.py)

import math

#Conversion Functions
def dms_to_dd(start_degrees: int, start_minutes: int, start_seconds: float) -> float:
    #Converts Degrees, Minutes, Seconds (DMS) to Decimal Degrees (DD).
    #DD = D + M/60 + S/3600 (Source: Fundamental geographical conversion)
    decimal_degrees = start_degrees + (start_minutes / 60.0) + (start_seconds / 3600.0)
    return decimal_degrees
def dd_to_rad(decimal_degrees: float) -> float:
    #Converts Decimal Degrees to Radians.
    #Radians = DD * (PI / 180) (Source: Fundamental angular conversion)
    radians = decimal_degrees * (math.pi / 180.0)
    return radians

#Distance Calculation

def calculate_distance(origin_latitude_rad: float, origin_longitude_rad: float, 
                       destination_latitude_rad: float, destination_longitude_rad: float, 
                       earth_radius: float) -> float:
    delta_phi = destination_latitude_rad - origin_latitude_rad
    delta_lambda = destination_longitude_rad - origin_longitude_rad 
    #Calculate Haversine intermediate value 'a'
    #a = sin²(Δφ/2) + cos(φA) * cos(φB) * sin²(Δλ/2) [2]
    haversine_a = (math.sin(delta_phi / 2.0) ** 2) + \
        (math.cos(origin_latitude_rad) * math.cos(destination_latitude_rad) * (math.sin(delta_lambda / 2.0) ** 2))
    #Calculate Haversine intermediate value 'c'
    #c = 2 * atan2( sqrt(a), sqrt(1−a) ) [2]
    haversine_c = 2.0 * math.atan2(math.sqrt(haversine_a), math.sqrt(1.0 - haversine_a)) 
    #Calculate final distance 'd'
    #d = R * c [2]
    geodesic_distance_km = earth_radius * haversine_c
    return geodesic_distance_km

#Fare Calculation

def calculate_fare(geodesic_distance_km: float, full_fare: float) -> float:
    exponent_value = 3.0 - geodesic_distance_km
    fare_reduction = 1.0 / (0.4 + math.exp(exponent_value))
    reduced_fare = full_fare - fare_reduction
    final_fare = round(reduced_fare * 10.0) / 10.0
    return final_fare