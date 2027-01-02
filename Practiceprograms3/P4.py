#Use Matplotlib to plot a line graph.
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5] #x
marks = [40, 55, 60, 75, 90]#y

plt.plot(days, marks, marker="o")#marker=0 puts dot on every line
plt.title("Marks Over 5 Days")
plt.xlabel("Day")
plt.ylabel("Marks")
plt.show()
plt.savefig("graph.png")