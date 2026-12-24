import pandas as pd
import matplotlib as mp

# 전처리 대상 데이터 불러오기
df = pd.read_csv("dataset/GaltonFamilies.csv")
# print(df.info())

# DATA FRAME에서 사용하는 전용 자료형으로 변환하는 함수
df = df.convert_dtypes()  
# print(df.info())

# 훈련에 사용할 컬럼 선택
selected_columnes = ["father", "mother", "gender", "childHeight"]
df = df[selected_columnes]

# 처리 결과 출력
df.to_csv("dataset/Galton_preprocessed.csv")
