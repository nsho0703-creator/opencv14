# print("rps/__init__.py")

VERSION = 0.1

# 하위 모듈 import 및 연결 : 패키지 import 시, 어떤 하위 모듈을 붙여줄 지 결정
from . import (
    game,
    capture,
    evaluate,
    prepare_dataset,
    train,
    model_transfer,
    train_transfer,
)

# 공개 범위 설정
__all__ = [
    "capture",
    "prepare_dataset",
    "train",
    "game",
    "evaluate",
    "model_transfer",
    "train_transfer",
]
