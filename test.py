def test_match(point: tuple) -> str:
    ret = ""
    match point:
        case (0, 0):
            ret = "원점"
        case (0, y):
            ret = f"y축 위의 점, y={y}"
        case (x, 0):
            ret = f"x축 위의 점, x={x}"
        case (x, y):
            ret = f"원점도, 축 위에 있지도 않은 좌표 ({x},{y})"
        case _:
            raise ValueError("좌표가 아닙니다!")  # raise == 예외 발생

    return ret
