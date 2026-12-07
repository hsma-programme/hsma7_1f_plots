import matplotlib.pyplot as plt

clinic = ["A", "B", "C", "D", "E"]
patients = [23, 17, 35, 8, 29]

fig, ax = plt.subplots(figsize=(6, 4))

ax.bar(clinic, patients)

ax.set_xlabel("Clinic")
ax.set_ylabel("Number of patients")
ax.set_title("Attendance in clinics A-E")

plt.show()
