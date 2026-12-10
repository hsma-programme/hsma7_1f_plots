import matplotlib.pyplot as plt

clinic_a = [9, 9, 13, 4, 9, 7, 4, 4, 7, 3, 7, 16, 6, 8, 6, 2, 24, 11, 1, 7,
            4, 3, 7, 4, 12, 3, 4, 3, 7, 5, 8, 2, 5, 11, 8, 5, 11, 12, 2, 5]
clinic_b = [11, 5, 6, 13, 12, 8, 10, 11, 11, 13, 11, 10, 9, 13, 3, 10, 10, 6, 11, 8,
            13, 10, 12, 14, 11, 7, 5, 15, 10, 8, 10, 9, 13, 10, 10, 8, 11, 7, 12, 15]

fig, ax = plt.subplots(figsize=(6, 4))
ax.boxplot([clinic_a, clinic_b], tick_labels=['Clinic A', 'Clinic B'])
ax.set_ylabel('Waiting time (minutes)')
ax.set_title('Waiting times by clinic')
plt.show()
