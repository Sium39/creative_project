import time
import random

def sensor_simulation():
    print("Simulating sensor data stream...")
    for i in range(10):
        simulated_distance = random.uniform(10.0, 100.0)
        print(f"Simulated sensor reading {i+1}: {simulated_distance:.2f} cm")
        time.sleep(1)

if __name__ == "__main__":
    sensor_simulation()
