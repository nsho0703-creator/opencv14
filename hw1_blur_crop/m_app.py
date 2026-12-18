import cv2
from m_blurANDcrop import CropImage,blur_Kernel,brush_size,setBrushSize,setBlurKernel
# from m_blur import BlurImage


windowName = "menual Crop & blur"
file_name = "img/ganadi.png"

# 이미지 읽어오기
original = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)

# 이미지 read 예외처리
if original is None:
    print("이미지를 불러올 수 없습니다.")
    exit()

cv2.imshow(windowName,original)

# window 생성
cv2.namedWindow(windowName)

# 마우스 이벤트 콜백 함수
cv2.setMouseCallback(windowName, CropImage, original)

# 블러 사이즈 조절 용 트랙바 생성 함수
cv2.createTrackbar("brush size", windowName, brush_size, 100, setBrushSize)

# 블러 kernel 조절 용 트랙바 생성 함수
cv2.createTrackbar("kernel", windowName, blur_Kernel, 31, setBlurKernel)

while True:
    key = cv2.waitKey(1)
    # print(key)
    if key == 27:  # ESC
        break
    elif key == 13: # Enter
        croped = cv2.imread("img/croped.png")
         # 윤곽선
        edge = cv2.Canny(croped, 100, 200) 
        # edge = cv2.bitwise_not(edge)
        cv2.imwrite("img/edge.png",edge)
        cv2.imshow("edge", edge)
        
cv2.destroyAllWindows()

# ### 보충 사항 ###
# 커널, 브러시 사이즈 조절 슬라이드바 만들기
# ctrl 누르지 않은 상태에서 lbutton up 일 때에도 이미지 슬라이싱 되도록 
# imwrite를 통하지 않고 crop->app로 ndarray 이미지 객체 넘기기