import cv2
import sys

file_name = "img/ganadi.png"
# file_name = "img/bird.jpg"


def main():
    # 이미지 읽어오기
    original = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)

    # 이미지 read 예외처리
    if original is None:
        print("이미지를 불러올 수 없습니다.")
        exit()
    # 이진화
    # _, binary = cv2.threshold(original, 70, 255, cv2.THRESH_OTSU)

    # 블러링
    gaussian_blur = cv2.GaussianBlur(original, (5, 5), 0)

    # 윤곽선
    edge = cv2.Canny(gaussian_blur, 100, 200)
    edge = cv2.bitwise_not(edge)



    cv2.imshow("edge", edge)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_name = sys.argv[1]
    main()


# 일반 - 드래그,
# ctrl+드래그 - 블러, 
# ender - edge 검출, 