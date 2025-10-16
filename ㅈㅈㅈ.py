import random

def number_guessing_game():
    """
    1부터 100 사이의 임의의 숫자를 맞추는 숫자 추측 게임입니다.
    """
    # 1부터 100 사이의 임의의 정수를 생성합니다.
    secret_number = random.randint(1, 100)
    attempts = 0
    guess = 0

    print("🎉 숫자 추측 게임에 오신 것을 환영합니다! 🎉")
    print("제가 1부터 100 사이의 숫자 하나를 생각했습니다. 맞춰보세요!")

    # 사용자가 정답을 맞출 때까지 계속 반복합니다.
    while guess != secret_number:
        try:
            # 사용자로부터 숫자 입력을 받습니다.
            guess_input = input("추측한 숫자를 입력하세요: ")
            guess = int(guess_input)
            attempts += 1

            # 사용자의 추측과 비밀 숫자를 비교합니다.
            if guess < secret_number:
                print("⬆️ 더 큰 숫자입니다!")
            elif guess > secret_number:
                print("⬇️ 더 작은 숫자입니다!")
            else:
                print(f"✨ 축하합니다! {attempts}번 만에 정답을 맞추셨습니다!")
                print(f"정답은 바로 {secret_number}였습니다.")

        except ValueError:
            # 사용자가 숫자가 아닌 값을 입력했을 경우 예외 처리
            print("⚠️ 유효한 숫자를 입력해주세요.")

# 이 스크립트 파일이 직접 실행될 때만 게임을 시작합니다.
if __name__ == "__main__":
    number_guessing_game()
