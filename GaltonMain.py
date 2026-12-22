import pandas as pd
import joblib
import os  # 디랙터리 조회, 생성, 삭제 등

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def load_data(path: str) -> pd.DataFrame:
    # doc string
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

    # X = 문제, Y = 정답
    X = df.drop(columns=["childHeight"])
    Y = df["childHeight"]
    return train_test_split(X, Y, test_size=0.2, random_state=16888)


def build_pipeline():
    """인코딩 + 스케일링 + 모델을 하나로 묶은 Pipeline 생성"""

    categorical_features = ["gender"]
    numeric_features = ["father", "mother"]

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
            ("model", LinearRegression()),
        ]
    )
    return pipeline


def train_model(model: Pipeline, X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """데이터 학습, 학습 결과 반환

    Args:
        model (Pipeline): _description_
        X_train (pd.DataFrame): _description_
        y_train (pd.Series): _description_

    Returns:
        Pipeline: Pipeline
    """
    return model.fit(X_train, y_train)  # fit == 데이터 학습 함수


def evaluate_model(model: Pipeline, X_test: pd.DataFrame, y_test: pd.Series) -> None:
    """

    Args:
        model (Pipeline): _description_
        X_test (pd.DataFrame): _description_
        y_test (pd.Series): _description_
    """

    y_pred = model.predict(X_test)  # 모델 예측

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = mse**0.5
    r2 = r2_score(y_test, y_pred)

    print("MAE : ", mae)  # 오차 제곱 평균
    print("MSE : ", mse)  # 오차 절대값 평균
    print("RMSE : ", rmse)
    print("R2 : ", r2)


def save_model(model: Pipeline, model_path: str) -> None:
    os.makedirs(
        os.path.dirname(model_path), exist_ok=True
        # os.paht.dirname(model_path), exist_ok=True
    )  # os.path.dirname:경로를 알아서 추출해 내주는 함수
    joblib.dump(model, model_path)
    print(f"[OK] Saved model->{model_path}")


def main():
    # 1. 데이터 로드
    df = load_data("dataset/Galton_preprocessed.csv")

    # 2. 데이터 분리
    X_train, X_test, y_train, y_test = split_data(df)

    # 3. 파이프라인 생성
    model = build_pipeline()

    # 4. 훈련
    model = train_model(model, X_train, y_train)

    # 5. 평가
    evaluate_model(model, X_test, y_test)

    # 6. 저장
    save_model(model,"models/Galton_pipeline.joblib")


if __name__ == "__main__":
    main()
