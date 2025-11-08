import matplotlib.pyplot as plt

categories = ["math","physics","english","chemistry","tamil","c programming","graphics"]
scores = [54,86,83,74,83,51,73]

plt.bar(categories,scores,color = "pink")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("Exam scores by subjects")
plt.grid()
plt.show()