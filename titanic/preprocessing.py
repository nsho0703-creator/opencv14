import pandas as pd
import matplotlib as mp

df = pd.read_csv("dataset/train.csv")
print(df.info())


df = df.convert_dtypes()  # null 값을 허용하는 클래스형 랩핑된 자료형으로 변환하는 함수
print(df.info())

df["Age"] = df["Age"].fillna(
    df["Age"].median()
)  # 숫자형 데이터 결측치는 중앙값으로 대체

df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)  # 범주형 데이터의 결측치는 최빈값으로 대체

df = df.drop(columns=["Cabin"]) # 결측치가 많은 항목 삭제

print(df.info())
print(df["Age"].describe())

Q1 = df["Age"].quantile(0.25)
Q3 = df["Age"].quantile(0.75)

IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df = df[(df["Age"] >= lower) & (df["Age"] <= upper)]
print(df["Age"].describe())

# 훈련에 사용할 컬럼 선택
selected_columnes = [
    "Survived",
    "Pclass",
    "Sex",
    "Age",
    "SibSp",
    "Parch",
    "Fare",
    "Embarked",
]

df = df[selected_columnes]
df.info()

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

df.info()
print(df.head(10))

df.to_csv("dataset/titanic_preprocessed.csv")