import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

father_height = [165, 168, 170, 172, 175, 178, 180]
child_height = [170, 172, 174, 150, 178, 181, 207]

X = np.array(father_height).reshape(-1, 1)  # 1행짜리 2차원 배열로 변환
Y = np.array(child_height)

model = LinearRegression()
model.fit(X, Y)

pred=model.predict([[174]])
print("아빠 키 174, 자녀키 예측 : ", pred)

X_line = np.linspace(min(father_height), max(father_height), 100).reshape(-1, 1)
Y_line = model.predict(X_line)

plt.scatter(father_height,child_height,label = "Data")
plt.plot(X_line,Y_line,label="Linear Regression")

plt.xlabel("Father Height (cm)")  
plt.ylabel("Child Height (cm)")  
plt.title("Simple Linear Regression")
plt.legend()

plt.show()


