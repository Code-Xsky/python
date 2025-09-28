# Start Matplotlip 13.42 _ 16.01 End Matplotlip
# Mysql start 18.30 


import matplotlib.pyplot as plt

x = ["Part1", "Part2", "Part3", "Part4", "Part5"]
y = [80, 67, 77, 95, 88]

# By using list of color set different color to bars
colors = ["red", "green", "yellow", "blue", "orange"]
plt.bar(x, y, color = colors)
plt.xlabel("Parts of harry potter", fontsize = 14)
plt.ylabel("Popularity of harry potter", fontsize = 14)
plt.title("Harry Potter Popularity Of Different Parts", fontsize = 15)
plt.show()