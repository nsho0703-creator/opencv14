import cv2
import sys
import numpy as np

# 동영상 열기
video_name = "video/shapes_movement.mp4"

def getHSV(event, x, y, flags, userdata) :
    if event == cv2.EVENT_LBUTTONDOWN :
        h, s, v = userdata[y][x]
        print(f"h : {h}, s : {s}, v : {v}")

def main():
    cap = cv2.VideoCapture(video_name)

    if not cap.isOpened():
        print("동영상을 열 수 없습니다.")
        exit()

    # ==============================반복
    # 프레임 가져오기
    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # 이미지 처리
        # hsv 변환
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # 노이즈 제거(blur)
        blur = cv2.GaussianBlur(hsv, (5, 5), 0)

        # blue 마스크 생성
        # HSV
        lower = np.array([80, 100, 100])
        upper = np.array([120, 255, 255])
        mask_blue = cv2.inRange(blur, lower, upper)

        # 윤곽선 추출
        contours, _ = cv2.findContours(
            mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        # 사각형 출력
        for contour in contours:
            x, y, w, h = cv2.boundingRect(contour)
            if cv2.contourArea(contour) < 1000: # 노이즈 필터링
                continue
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2) 
            cv2.putText(
                frame, "Blue", (x, y - 5), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 255), 2
            ) # 텍스트 출력

        # WINDOW에 출력
        cv2.imshow("mask", mask_blue)
        cv2.imshow("Moving Objects", frame)
        if cv2.waitKey(30) == 27:
            break
    # ==============================반복
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            video_name = int(sys.argv[1])
        except ValueError:
            print("동영상 파일을 불러옵니다.")
            video_name = sys.argv[1]
      
        main()
