import matplotlib.pyplot as plt

departments = ["IT","Finance","HR"]
salaries = [75000,85000,100000]

plt.bar(departments,salaries,color = ["orange","pink","skyblue"])
plt.title("Average salaries by DEPT")
plt.xlabel("DEPT")
plt.ylabel("AVG SALARY")
plt.show()

plt.barh(departments,salaries,color = "brown")
plt.title("Average salaries by DEPT")
plt.xlabel("DEPT")
plt.ylabel("AVG SALARY")

plt.show()