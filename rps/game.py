# print(__name__)
import argparse
import random
import cv2
from PIL import Image
from .common import load_model, predict #  내 패키지에서 찾는다 
# from common import load_model, predict 
from rps.model import CLASSES # 내 패키지에서 찾는다 
# from model import CLASSES


def judge(player, computer):
    if player == computer:
        return 'Draw'
    if (player, computer) in [('rock', 'scissors'), ('scissors', 'paper'), ('paper', 'rock')]:
        return 'Win'
    return 'Lose'

def gameMenu():
    print("#########################################")
    print("############### GAME MENU ###############")
    print("#########################################\n")
    print("* 가위, 바위, 보 사진 찍기-------------- 1")
    print("* train/test set 분류------------------- 2")
    print("* 모델 학습----------------------------- 3")
    print("* 가위, 바위, 보 게임 시작-------------- 4")
    print("* 전이 학습----------------------------- 5")
    print("* 모델 평가----------------------------- 6")
    print("* 전이 학습 모델 평가-------------------- 7")
    print("* 전이 학습 모델 게임-------------------- 8")
    print("* 프로그램 종료------------------------- 0\n")
    return input("모드 : ")

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument('--camera', type=int, default=0)
    parser.add_argument('--threshold', type=float, default=0.7)
    args = parser.parse_args()
    if not 0 <= args.threshold <= 1:
        parser.error('threshold must be between 0 and 1')
    model = load_model()
    cap = cv2.VideoCapture(args.camera)
    wins = losses = draws = 0
    message = 'Place your hand in the box, then press SPACE'
    try:
        if not cap.isOpened():
            raise SystemExit('Camera unavailable. Try --camera 1 or check camera permissions.')
        while True:
            ok, frame = cap.read()
            if not ok:
                print('Camera frame unavailable.')
                break
            frame = cv2.flip(frame, 1)
            h, w = frame.shape[:2]
            side = int(min(h, w) * 0.7)
            # side = int(min(h, w) * 0.55)
            x, y = (w - side) // 2, (h - side) // 2
            roi = frame[y:y+side, x:x+side].copy()
            rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)
            label, confidence, _ = predict(model, Image.fromarray(rgb))
            cv2.rectangle(frame, (x, y), (x+side, y+side), (0, 255, 0), 2)
            lines = [f'Live: {label} {confidence:.1%}', f'W: {wins}  L: {losses}  D: {draws}', message, 'SPACE: play | R: reset | Q: quit']
            for i, line in enumerate(lines):
                cv2.putText(frame, line, (10, 25 + i*25), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (0,0,0), 3, cv2.LINE_AA)
                cv2.putText(frame, line, (10, 25 + i*25), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (255,255,255), 1, cv2.LINE_AA)
            cv2.imshow('Rock-Paper-Scissors', frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord('q'), 27):
                break
            if key == ord('r'):
                wins = losses = draws = 0
                message = 'Score reset'
            if key == ord(' '):
                if confidence < args.threshold:
                    message = 'Low confidence. Try again.'
                    continue
                computer = random.choice(CLASSES)
                result = judge(label, computer)
                wins += result == 'Win'
                losses += result == 'Lose'
                draws += result == 'Draw'
                message = f'You: {label} | PC: {computer} | {result}'
                print(message)
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    run()