import cv2
import sys

camera = "video/shapes_movement.mp4"


def main():
    cap = cv2.VideoCapture(camera)

    if not cap.isOpened():
        print("동영상을 열 수 없습니다.")
        exit()

    # 직전 프레임의 객체 중심 좌표 리스트
    prev_centers = []

    while True:
        # 프레임 한 장 읽어오기
        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        _, binary = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
        contours, _ = cv2.findContours(
            binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        current_object = []
        for contour in contours:
            x, y, w, h = cv2.boundingRect(contour)
            cx = x + w // 2
            cy = y + h // 2
            current_object.append((x, y, w, h, cx, cy))

            for x, y, w, h, cx, cy in current_object:
                is_right_moving = False
                for pcx, pcy in prev_centers:
                    distance = abs(cx - pcx) + abs(cy - pcy)
                    if distance < 80:
                        if cx > pcx:
                            is_right_moving = True
                        break
                    
                if is_right_moving:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0,255), 2)
            
            prev_centers = [(cx, cy) for _, _, _, _, cx, cy in current_object]

        cv2.imshow("Moving Objects", frame)
        if cv2.waitKey(1) == 27:
            break   

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            video = int(sys.argv[1])
        except ValueError:
            print("동영상 파일을 불러옵니다.")
            video = sys.argv[1]
        main()
