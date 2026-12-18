import cv2
import numpy as np

x1, y1 = 0, 0
brush_size = 30
blur_Kernel = 5


# 블러 브러시 함수
def BlurImage(event, x, y, flags, target):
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
