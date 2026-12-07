import matplotlib.pyplot as plt

time = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
patients = [3, 7, 2, 1, 4, 8, 1, 2, 3, 12]

fig, ax = plt.subplots(figsize=(6, 4))

ax.plot(time, patients, color="red", linestyle="--")

ax.set_xlabel("Time")
ax.set_ylabel("Number of patients")
ax.set_title("Number of patients over time")

plt.show()
