# import rps.capture
# import rps.prepare_dataset
# import rps.train
# import rps.game

from rps import * # 

#main.py 파일을 실행시키면, game 메뉴가 출력됩니다.
# 1. 가위, 바위, 보 사진 찍기
# 2. train/test set 분류
# 3. 모델 학습
# 4. 가위, 바위, 보 게임 시작
def main():
    while True:
        print("#########################################")
        print("############### GAME MENU ###############")
        print("#########################################\n")
        print("* 가위, 바위, 보 사진 찍기-------------- 1")
        print("* train/test set 분류------------------- 2")
        print("* 모델 학습----------------------------- 3")
        print("* 가위, 바위, 보 게임 시작-------------- 4\n")
        print("* 프로그램 종료------------------------- 5\n")
        mode = input("모드 : ")
        print("\n\n")
        
        if mode == "1":
            print("1. 사진 찍기")
            capture.main()
        elif mode == "2":
            print("2. 분류")
            prepare_dataset.main()
        elif mode == "3":
            print("3. 모델 학습")
            train.main()
        elif mode == "4":
            print("4. 게임 시작")
            game.main()
        elif mode == "5":
            print("#########################################")
            print("############ 프로그램 종료 ##############")
            print("#########################################\n")
            break
        else:
            print("1 ~ 4의 숫자를 입력해 주세요!")    
            
        print("\n\n")
if __name__ == "__main__":
    main()