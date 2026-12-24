import cv2
from crop import mouse_event
from blur import (
    bulerMouse,
    blurBrush,
    setBrushSize,
    setBlurKernel,
    brush_size,
    blur_Kernel,
)



# 이미지 읽어오기
original = cv2.imread("img/ganadi.png")

# 이미지 read 예외처리
if original is None:
    print("이미지를 불러올 수 없습니다.")
    exit()

# window 생성
cv2.namedWindow("Blur Paint")

# 마우스 이벤트 콜백 함수(블러링)
cv2.setMouseCallback("Blur Paint", blurBrush, original)

# 블러 브러쉬 사이즈 조절 용 트랙바 생성 함수
cv2.createTrackbar("brush size", "Blur Paint", brush_size, 100, setBrushSize)

# 블러 kernel 조절 용 트랙바 생성 함수
cv2.createTrackbar("kernel", "Blur Paint", blur_Kernel, 31, setBlurKernel)

# ESC 입력 시, 종료
while True:
    cv2.imshow("Blur Paint", original)
    key = cv2.waitKey(1)
    if (blur_Kernel % 2) == 0:
        blur_Kernel = cv2.setTrackbarPos("kernel", "Bler Paint", blur_Kernel + 1)
    if key == 27:  # ESC
        break
cv2.destroyAllWindows()
