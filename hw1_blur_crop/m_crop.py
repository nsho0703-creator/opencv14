import cv2


x1, y1 = 0, 0  # 시작 좌표


def CropImage(event, x, y, flags, original):
    global x1, y1  # 시작 좌표

    # alt키 입력
    if flags & cv2.EVENT_FLAG_CTRLKEY:
        
        # 마우스 좌클릭
        if event == cv2.EVENT_LBUTTONDOWN:
            x1, y1 = x, y

        # 드래그 중(event flag는 바이너리로 특정 비트가 set 되면 해당 동작을 하고 있는 것으로 인식, 여러 비트가 set 되었을 경우 동작이 중복되어 flag가 발생할 수 있기 때문에 & 연산)
        elif event == (cv2.EVENT_MOUSEMOVE and (flags & cv2.EVENT_FLAG_LBUTTON)):
            display = original.copy()
            cv2.rectangle(display, (x1, y1), (x, y), (0, 255, 0), 2)
            cv2.imshow("menual Crop & blur", display)

        # 마우스 좌클릭 해제
        elif event == cv2.EVENT_LBUTTONUP:
            # 마우스 좌클릭 해제 시, 좌표 정렬 ==> 사각형은 무조건 좌상단 좌표, 우하단 좌표를 특정 매개 변수에 대입해야하기 때문
            left, right = sorted((x, x1))
            top, bottom = sorted((y, y1))

            # 이미지 슬라이싱
            crop = original[top:bottom, left:right].copy()  # ndarray는 slice후 가공을 하게 되면 원본에 손상이 되기 때문에 copy()후 처리 - 이런 설계의 이유는 복사를 통해 메모리 손실, 연산 속도 저하 되는 것을 막기 위해서(Numpy는 데이터 처리용 모듈)

            if crop.size == 0:
                print("선택 영역이 너무 작거나 잘못되었습니다.")
                return

            cv2.imshow("menual Crop & blur", crop)
    
        
  


if __name__ == "__main__":
    original = cv2.imread("img/ganadi.png")

    if original is None:
        print("이미지를 불러올 수 없습니다.")
        exit()

    cv2.imshow("Viewer", original)

    cv2.setMouseCallback("Viewer", CropImage, original)

    cv2.waitKey(0)

    cv2.destroyAllWindows()
