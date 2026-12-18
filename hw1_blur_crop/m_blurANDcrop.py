import cv2
import numpy
from hw1_blur_crop.m_blur import BlurImage
x1, y1 = 0, 0  # 시작 좌표
brush_size = 30
blur_Kernel = 5

# 브러쉬 사이즈 트랙바 콜백 함수
def setBrushSize(tbarValue):
    global brush_size
    brush_size = tbarValue

# kernel 트랙바 콜백 함수
def setBlurKernel(tbarValue):
    global blur_Kernel
    blur_Kernel = tbarValue


def CropImage(event, x, y, flags, original):
    global x1, y1  # 시작 좌표
    global imgOutput
    
    # ctrl키 입력
    if flags & cv2.EVENT_FLAG_CTRLKEY:

        # 마우스 좌클릭
        if event == cv2.EVENT_LBUTTONDOWN:
            x1, y1 = x, y

        # 드래그 중(event flag는 바이너리로 특정 비트가 set 되면 해당 동작을 하고 있는 것으로 인식, 여러 비트가 set 되었을 경우 동작이 중복되어 flag가 발생할 수 있기 때문에 & 연산)
        elif (flags & cv2.EVENT_FLAG_LBUTTON) and (event == cv2.EVENT_MOUSEMOVE):

            # original을 그대로 사용하게 되면 그려지는 궤적 모두가 출력되어 이미지를 덮게 됨
            # cv2.rectangle(original, (x1, y1), (x, y), (0, 255, 0), 4)
            
            display = original.copy()
            cv2.rectangle(display, (x1, y1), (x, y), (0, 255, 0), 4)
            original = display

        # 마우스 좌클릭 해제
        elif event == cv2.EVENT_LBUTTONUP:
            # 마우스 좌클릭 해제 시, 좌표 정렬 ==> 사각형은 무조건 좌상단 좌표, 우하단 좌표를 특정 매개 변수에 대입해야하기 때문
            left, right = sorted((x, x1))
            top, bottom = sorted((y, y1))

            # 이미지 슬라이싱
            original = original[
                top:bottom, left:right
            ] # ndarray는 slice후 가공을 하게 되면 원본에 손상이 되기 때문에 copy()후 처리 - 이런 설계의 이유는 복사를 통해 메모리 손실, 연산 속도 저하 되는 것을 막기 위해서(Numpy는 데이터 처리용 모듈)

            # 이미지 슬라이싱 실패? 예외처리
            if original.size == 0:
                print("선택 영역이 너무 작거나 잘못되었습니다.")
                return
            
            cv2.imwrite("img/croped.png",original)
 
    else:
        if event == cv2.EVENT_MOUSEMOVE and flags & cv2.EVENT_FLAG_LBUTTON:
            # 브러시 영역 계산
            # 윈도우 내부 좌표 값만 사용 하도록
            x1 = max(0, x - brush_size)
            y1 = max(0, y - brush_size)
    
            x2 = min(original.shape[1], x + brush_size)
            y2 = min(original.shape[0], y + brush_size)
    
            # 영역 추출
            roi = original[y1:y2, x1:x2].copy()
    
            # 블러 처리
            blur = cv2.GaussianBlur(roi, (blur_Kernel, blur_Kernel), 0)
    
            # 다시 넣기
            original[y1:y2, x1:x2] = blur
                
    cv2.imshow("menual Crop & blur", original)
    
if __name__ == "__main__":
    original = cv2.imread("img/ganadi.png")

    if original is None:
        print("이미지를 불러올 수 없습니다.")
        exit()

    cv2.imshow("menual Crop & blur", original)

    cv2.setMouseCallback("menual Crop & blur", CropImage, original)

    cv2.waitKey(0)

    cv2.destroyAllWindows()