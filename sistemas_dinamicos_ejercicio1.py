
import matplotlib.pyplot as plt

X0=1
x=X0
eje_i=[]
eje_xi=[]
print (0, X0)
eje_i.append(0)
eje_xi.append(X0)
for i in range (100):
    x= x +3
    
    print (i+1 , x)
    eje_i.append(i+1)
    eje_xi.append(x)

fig, ax = plt.subplots()
ax.scatter(eje_i, eje_xi, s=8, color="purple")
ax.set_xlabel("i")
ax.set_ylabel("xi")
plt.show()
