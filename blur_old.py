import cv2
import numpy as np

x1, y1 = 0, 0
brush_size = 30
blur_Kernel = 1


# 브러쉬 사이즈 트랙바 콜백 함수
def setBrushSize(tbarValue):
    global brush_size
    brush_size = tbarValue

# kernel 트랙바 콜백 함수
def setBlurKernel(tbarValue):
    global blur_Kernel
    blur_Kernel = tbarValue


# 블러 사각형 생성 함수
def bulerMouse(event, x, y, flags, original):
    # 시작 좌표
    global x1, y1

    # 마우스 Down - 시작 좌표 구하기
    if event == cv2.EVENT_LBUTTONDOWN:
        x1, y1 = x, y

    # 마우스 Down & Move - 블러 처리 영역 그리기
    elif event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
        display = original.copy()
        cv2.rectangle(display, (x1, y1), (x, y), (0, 0, 255), 1)
        cv2.imshow("Original", display)

    # 마우스 up - 끝 좌표까지 구한 후, 시작 - 끝 좌표 슬라이싱, 블러링
    elif event == cv2.EVENT_LBUTTONUP:
        left, right = sorted((x, x1))
        top, bottom = sorted((y, y1))
        crop = original[top:bottom, left:right]
        cv2.blur(crop, (60, 60), dst=crop)

        original[top:bottom, left:right] = crop

        cv2.imshow("Original", original)


# 블러 브러시 함수
def blurBrush(event, x, y, flags, target):
    if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
        # 브러시 영역 계산
        # 마이너스 좌표 영역
        x1 = max(0, x - brush_size)
        y1 = max(0, y - brush_size)

        # 플러스 좌표 영역
        x2 = min(target.shape[1], x + brush_size)
        y2 = min(target.shape[0], y + brush_size)

        # 영역 추출
        roi = target[y1:y2, x1:x2]

        # 블러 처리
        blur = cv2.GaussianBlur(roi, (blur_Kernel, blur_Kernel), 0)

        # 다시 넣기
        target[y1:y2, x1:x2] = blur
