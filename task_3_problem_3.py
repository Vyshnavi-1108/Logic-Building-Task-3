# Sensor Data Validation
# list of sensor data
sensor_readings = [3, 4, 7, 8, 10, 12, 5]
valid_readings = []
# checking each reading with its hour index
for index in range(len(sensor_readings)):
    reading = sensor_readings[index]
    if reading % 2 == 0:
        valid_readings.append((index, reading)) #adding index and readimg
print("Valid Sensor Readings (Hour, Value):")
print(valid_readings)
