import matplotlib.pyplot as plt

x_values = [ 1,2,3,4,5]
y_values = [20,40,60,80,10]

plt.plot(x_values,y_values)

plt.xlabel("X Axis values")
plt.ylabel("Y Axis values")
plt.title("My First MatPlot Plot")
plt.show()

plt.plot(x_values,y_values,color = "green",marker = "o")
plt.grid()
plt.show()