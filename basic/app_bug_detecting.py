import cv2
import numpy as np
import sys

file_name = "img/tomato.png"


def main():
    # ====================================================== 색상 영역 검출
    original = cv2.imread(file_name)
    if original is None:
        # print("이미지 불러오기 실패")
        return

    # # 1. hsv 변환
    hsv = cv2.cvtColor(original, cv2.COLOR_BGR2HSV)
    # cv2.imshow("hsv변환", hsv)

    # 2. 노이즈 제거(Blur)
    blur = cv2.GaussianBlur(hsv, (5, 5), 0)
    blur_resize = cv2.resize(blur, None, fx=0.5, fy=0.5)
    cv2.imshow("blur", blur_resize)

    # 3. red 범위 설정
    lower_p = np.array([0, 100, 100])
    upper_p = np.array([13, 255, 255])

    lower_m = np.array([170, 100, 100])
    upper_m = np.array([180, 255, 255])

    # 4. 마스크 생성
    mask_m = cv2.inRange(blur, lower_m, upper_m)
    mask_p = cv2.inRange(blur, lower_p, upper_p)
    mask_sum = mask_m | mask_p
    # cv2.imshow("mask for red color detect", mask_sum)

    # 5. 윤곽선 검출
    contours, contours_mat = cv2.findContours(
        mask_sum, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    result = original.copy()
    for contour in contours:  # 원 검출

        area = cv2.contourArea(contour)  # 도형의 면적 구하는 함수
        if area < 10000:
            # print(area)
            continue

        perimeter = cv2.arcLength(contour, True)  # 도형의 둘레 길이 구하는 함수
        if perimeter == 0:
            continue

        circularity = (
            4 * np.pi * area / (perimeter**2)
        )  # 같은 둘레의 도형 중, 원넓이가  가장 넓음. 원에 가까울수록 1에 가까움.

        if (
            circularity <= 0.8
        ):  # 원에 가까운 도형만 검출하기 위해, 원의 원형도를 0.8로 설정
            continue

        M = cv2.moments(contour)  # 윤곽선을 통해 중심좌표를 출력하는 함수
        if M["m00"] != 0:
            # M["m00"]는 면적을 의미하며, 중심 좌표를 계산할 때 분모로 사용됩니다. M["m10"]과 M["m01"]은 각각 x와 y 방향의 모멘트를 나타내며, 이를 M["m00"]으로 나누어 중심 좌표를 구합니다.
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            cv2.circle(result, (cx, cy), 1, (0, 0, 255), -1)
            coord_text = f"({cx}, {cy})"
            cv2.putText(
                result,  # img
                coord_text,  # text
                (cx + 10, cy - 10),  # org
                cv2.FONT_HERSHEY_SIMPLEX,  # fontface
                1,  # fontScale
                (255, 255, 255),  # color
                2,  # thickness
            )

        cv2.drawContours(result, [contour], -1, (0, 255, 0), 3)

    # 8. 결과 출력
    result = cv2.resize(result, None, fx=0.5, fy=0.5)
    cv2.imshow("Result", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_name = sys.argv[1]

    main()
