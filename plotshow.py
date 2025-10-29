import matplotlib.pyplot as plt

fig = plt.figure()
fig.set_size_inches(5, 5)

x = [1, 2, 3, 4, 5]
y = [x*2 for x in x]

plt.plot(x, y)
plt.show()
