import matplotlib.pyplot as plt

frequency = [30, 35, 40, 45, 50, 60, 70]
motor_speed = [898, 1048, 1198, 1348, 1497, 1797, 2096]

plt.figure(figsize=(9, 6))
plt.plot(frequency, motor_speed, marker='o', linestyle='-', color='g', label='Measured Motor Speed (RPM)')

plt.title('Motor Speed vs. Inverter Frequency', fontsize=14)
plt.xlabel('Frequency (Hz)', fontsize=12)
plt.ylabel('Rotational Speed (RPM)', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()

plt.tight_layout()
plt.show()
