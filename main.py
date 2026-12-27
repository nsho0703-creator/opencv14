# import rps.capture
# import rps.prepare_dataset
# import rps.train
# import rps.game

from rps import *  
from test import *

##########################################################################
# main.py 파일을 실행시키면, game 메뉴가 출력됩니다.
# 1. 가위, 바위, 보 사진 찍기
# 2. train/test set 분류
# 3. 모델 학습
# 4. 가위, 바위, 보 게임 시작
def main():
    while True:
        mode = game.gameMenu()
        # if mode == "1":
        #     print("1. 사진 찍기")
        #     capture.main()
        # elif mode == "2":
        #     print("2. 분류")
        #     prepare_dataset.main()
        # elif mode == "3":
        #     print("3. 모델 학습")
        #     train.main()
        # elif mode == "4":
        #     print("4. 모델 평가")
        #     evaluate.main()
        # elif mode == "5":
        #     print("5. 게임 시작")
        #     game.main()
        # elif mode == "0":
        #     print("#########################################")
        #     print("############ 프로그램 종료 ##############")
        #     print("#########################################\n")
        #     break
        # else:
        #     print("1 ~ 4의 숫자를 입력해 주세요!")

        match mode:
            case "1":   
                print("1. 사진 찍기")
                capture.run()
            case "2":
                print("2. 분류")
                prepare_dataset.run()
            case "3":
                print("3. 모델 학습")
                train.run()
            case "4":
                print("4. 게임 시작")
                game.run()
            case "5":
                print("5. 전이 학습")
                train_transfer.run()
            case "6":
                print("6. 모델평가")
                evaluate.run()
            case "7":
                print("7. 전이 학습 모델로 평가")
                model_transfer.run("evaluate")
            case "8":
                print("8. 전이 학습 모델로 게임")
                model_transfer.run("game")
                
            case "0":
                print("#########################################")
                print("############ 프로그램 종료 ##############")
                print("#########################################\n")
                break
            case _:
                print("1 ~ 7의 숫자를 입력해 주세요!")
                continue
        print("\n\n")
###########################################################################
# main.py 파일을 실행시키면, 튜플을 입력받습니다.
# 입력 받은 튜플(좌표) 정보를 넘겨서 test_match 함수를 통하여 좌표의 구조를 파악.
# 반환받은 좌표의 구조를 출력하세요
    
    # while True:
    #     try:
    #         pos = tuple(
    #             map(
    #                 int,
    #                 input("좌표를 입력하세요 ex.(1,3) : ").strip("(" ")").split(","),
    #             )
    #         )  # strip 특정 문자 제거, split특정 문자 기준 분할
            
    #         print(test_match(pos))
    #     except KeyboardInterrupt:
    #         break


if __name__ == "__main__":
    main()
