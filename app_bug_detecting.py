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

    # 1. hsv 변환
    hsv = cv2.cvtColor(original, cv2.COLOR_BGR2HSV)
    cv2.imshow("hsv변환", hsv)

    # 2. red 범위 설정
    lower_p = np.array([0, 100, 100])
    upper_p = np.array([13, 255, 255])
    
    lower_m = np.array([170, 100, 100])
    upper_m = np.array([180, 255, 255])

    # 3. 마스크 생성
    mask_m = cv2.inRange(hsv, lower_m, upper_m)
    mask_p = cv2.inRange(hsv, lower_p, upper_p)
    mask_sum = mask_m | mask_p
    cv2.imshow("mask for red color detect", mask_sum)

    # 4. 영역 추출
    result_sum = cv2.bitwise_and(original, original, mask=mask_sum)
    cv2.imshow("red color spaces detect result", result_sum)

    # ====================================================== 윤곽선 생성
    # 5. 그레이 스케일 변환
    gray = cv2.cvtColor(result_sum, cv2.COLOR_BGR2GRAY)
    cv2.imshow("convert gray scale", gray)
 
    # 6. 윤곽선 검출
    contours, contours_mat = cv2.findContours(gray, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    # contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 7. 윤곽선 그리기
    result = original.copy()
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 4000:
            continue
        cv2.drawContours(result, [cnt], -1, (0, 0, 255), 4)
    cv2.imshow("insert contours to original image", result)

    # 8. 결과 출력
    cv2.imshow("Result", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()



if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_name = sys.argv[1]

    main()
