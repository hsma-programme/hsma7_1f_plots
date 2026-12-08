import matplotlib.pyplot as plt

time = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
clinic_a = [3, 7, 2, 1, 4, 8, 1, 2, 3, 12]
clinic_b = [5, 4, 6, 3, 7, 5, 4, 6, 8, 9]

fig, ax = plt.subplots(figsize=(6, 4))

ax.plot(time, clinic_a, label="Clinic A")
ax.plot(time, clinic_b, label="Clinic B")

ax.set_xlabel("Time")
ax.set_ylabel("Number of patients")
ax.set_title("Patients per clinic")
ax.legend()

plt.show()
