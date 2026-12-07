import matplotlib.pyplot as plt

time = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
patients = [3, 7, 2, 1, 4, 8, 1, 2, 3, 12]

fig, ax = plt.subplots(figsize=(6, 4))

ax.scatter(time, patients)

ax.set_xlabel("Time")
ax.set_ylabel("Number of patients")
ax.set_title("Relationship between time and number of patients")

plt.show()
