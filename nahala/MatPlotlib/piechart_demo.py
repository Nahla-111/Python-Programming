import matplotlib.pyplot as plt

values = [40,50,70,80]
labels = ["rent","groceries,""transport","savings"]
explode = (0.1,0,0,0)

plt.pie(values,labels=labels,autopct ="%.1f%%",explode=explode)
plt.title("monthly piechart")