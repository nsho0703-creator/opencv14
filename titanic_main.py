import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


def load_data(path: str) -> pd.DataFrame:
    """전처리 완료된 CSV 로드
    Args:
        path (str): 대상 CSV파일의 경로
    Returns:
        pd.DataFrame: 로드 할 데이터
    """

    return pd.read_csv(path)


def split_data(df: pd.DataFrame) -> tuple:
    """x / y 분리 + train / test 분리

    Args:
        df (pd.DataFrame): 분리 대상 dataframe

    Returns:
        tuple: (train x, test x, train y, test y)
    """

    # X = 문제지, Y = 정답지
    X = df.drop(columns=["Survived"])  # 생존여부 항목 삭제
    Y = df["Survived"]

    return train_test_split(X, Y, test_size=0.2, random_state=41, stratify=Y) # stratify = 데이터를 나눌 때, Class 종류(?)의 비율을 같게 만들어라(분류 모델 만들 때, 학습 데이터와 평가 데이터의 균일함을 맞추기 위해 사용하는 값)


def build_pipeline():
    """인코딩 + 스케일링 + 모델을 하나로 묶은 Pipeline 생성"""

    categorical_features = ["Sex", "Embarked"]
    numeric_features = ["Pclass", "Age", "SibSp", "Parch", "Fare", "FamilySize"]

    preprocess = ColumnTransformer(
        transformers=[
            (
                "cat",
                OneHotEncoder(
                    handle_unknown="ignore"
                ),  # OneHotEncoder == 범주형 데이터 자동 인코딩
                categorical_features,
            ),
            (
                "num",
                StandardScaler(),  # StandardScaler == 가중치 조절을 위한, 데이터 스케일 변환
                numeric_features,
            ),
        ]
    )

    pipeline = Pipeline(
        steps=[
            ("preprocess", preprocess),
            ("model", LogisticRegression(max_iter=1000)),
        ]  # LogisticRegression == sklearn 내장 분류 모델
    )
    return pipeline


def train_model(model: Pipeline, X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """데이터 학습, 학습 결과 반환

    Args:
        model (Pipeline): _description_
        X_train (pd.DataFrame): _description_
        y_train (pd.Series): _description_

    Returns:
        Pipeline: _description_
    """
    return model.fit(X_train, y_train)  # fit == 데이터 학습 함수


def evaluate_model(model: Pipeline, X_test: pd.DataFrame, y_test: pd.Series) -> None:
    """

    Args:
        model (Pipeline): _description_
        X_test (pd.DataFrame): _description_
        y_test (pd.Series): _description_
    """
    y_pred = model.predict(X_test)  # 모델 예측치

    print("Accuracy : ", accuracy_score(y_test, y_pred))
    print("\nClassification Report")
    print(classification_report(y_test, y_pred))


def main():
    # 1. 데이터 로드
    df = load_data("dataset/titanic_preprocessed.csv")

    # 2. 데이터 분리
    X_train, X_test, y_train, y_test = split_data(df)

    # 3. 파이프라인 생성
    model = build_pipeline()

    # 4. 훈련
    model = train_model(model, X_train, y_train)

    # 5. 평가
    evaluate_model(model, X_test, y_test)


if __name__ == "__main__":
    main()
