import cv2
import sys
import numpy as np

# file_name = "img/bonobono.png"
file_name = "img/tomato.png"


def handle_HSV(event, x, y, flags, userdata):
    if event == cv2.EVENT_LBUTTONDOWN:
        h, s, v = userdata[y][x]
        print(f"H : {h}, S : {s}, V : {v}")


def main():
    original = cv2.imread(file_name)
    if original is None:
        print("이미지 읽기 실패")
        return  # 함수 내부라서 사용 가능

    hsv = cv2.cvtColor(original, cv2.COLOR_BGR2HSV)

    # red 범위
    lower_m = np.array([170, 100, 100])
    upper_m = np.array([180, 255, 255])
    lower_p = np.array([0, 100, 100])
    upper_p = np.array([13, 255, 255])

    # 마스크 생성
    mask_m = cv2.inRange(hsv, lower_m, upper_m)
    mask_p = cv2.inRange(hsv, lower_p, upper_p)
    mask_sum = mask_m | mask_p

    # 영역 추출
    result_sum = cv2.bitwise_and(original, original, mask=mask_sum)


    cv2.imshow("Mask2", mask_sum)
    cv2.imshow("Origina", original)
    cv2.imshow("Result2", result_sum)
    cv2.setMouseCallback("Result2", handle_HSV, original)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_name = sys.argv[1]

    main()
