import pandas as pd

df = pd.read_csv("dataset/student.csv")

methods = []
attributes = []

for name in dir(df): # 객체가 가지고 있는 변수와 메소드를 나열해 주는 함수(콘솔로)
    if name.startswith("_") : # 문자열 name이 문자 "_"로 시작하는지 여부를 True/False로 반환하는 함수
        continue
    try :
        attr = getattr(df, name) # df라는 객체의 name이라는 멤버를 str형으로 반환
    except Exception as e :
        continue
    
    if callable(attr) :
        methods.append(name)
    else :
        attributes.append(name)