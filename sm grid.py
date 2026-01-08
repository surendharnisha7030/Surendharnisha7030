import simpy
import numpy as np
import random
import matplotlib.pyplot as plt

# Constants
NUM_METERS = 20
NUM_SENSORS = 10
SIM_DURATION = 60  # seconds
LATENCY = 0.005  # 5ms fixed latency
BANDWIDTH = 1000  # Mbps (simplified)

class Device:
    def __init__(self, env, name, data_interval, control_center):
        self.env = env
        self.name = name
        self.data_interval = data_interval
        self.control_center = control_center
        self.action = env.process(self.run())

    def run(self):
        while True:
            # Generate data (e.g., energy usage, sensor reading)
            data = f"{self.name}_data_{self.env.now}"
            print(f"{self.env.now:.1f}s: {self.name} sending data")
            
            # Send via 5G network (with latency)
            yield env.timeout(LATENCY)
            self.control_center.receive_data(data)
            
            yield env.timeout(self.data_interval)

class ControlCenter:
    def __init__(self, env):
        self.env = env
        self.received_data = []

    def receive_data(self, data):
        self.received_data.append((self.env.now, data))
        print(f"{self.env.now:.1f}s: Control center received {data}")

# Setup simulation
env = simpy.Environment()
control_center = ControlCenter(env)

# Create devices
for i in range(NUM_METERS):
    Device(env, f"Meter_{i}", random.uniform(4, 6), control_center)  # 4-6s intervals
for i in range(NUM_SENSORS):
    Device(env, f"Sensor_{i}", random.uniform(1, 3), control_center)  # 1-3s intervals

# Run simulation
env.run(until=SIM_DURATION)

# Plot results
times, _ = zip(*control_center.received_data)
plt.hist(times, bins=20)
plt.xlabel("Time (s)")
plt.ylabel("Data Received Count")
plt.title("Smart Grid Data Traffic Over 5G")
plt.show()