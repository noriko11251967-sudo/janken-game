import random

CHOICES = ["グー", "チョキ", "パー"]
ALIASES = {
    "g": "グー", "ぐー": "グー", "gu": "グー", "ぐ": "グー",
    "c": "チョキ", "ちょき": "チョキ", "cho": "チョキ",
    "p": "パー", "ぱー": "パー", "pa": "パー", "ぱ",
    "グー": "グー", "チョキ": "チョキ", "パー": "パー"
}
QUIT_WORDS = {"q", "quit", "exit", "終了", "おわり", "終わり"}
BEATS = {"グー": "チョキ", "チョキ": "パー", "パー": "グー"}

def normalize(user_input: str):
    s = user_input.strip().lower()
    if s in QUIT_WORDS:
        return "QUIT"
    return ALIASES.get(s, None)

def judge(player: str, cpu: str) -> str:
    if player == cpu:
        return "あいこ"
    return "あなたの勝ち" if BEATS[player] == cpu else "あなたの負け"

def main():
    print("=== ジャンケンへようこそ！ ===")
    print("入力: グー/チョキ/パー  または  g/c/p")
    print("終了したいときは『終了』や『q』と入力してね。")
    wins = losses = draws = 0

    while True:
        user_raw = input("\n最初はグー！ ジャン・ケン…（g/c/p または 日本語）: ")
        norm = normalize(user_raw)
        if norm == "QUIT":
            break
        if norm is None:
            print("入力を判定できませんでした。例: g, c, p, グー, チョキ, パー")
            continue

        player = norm
        cpu = random.choice(CHOICES)
        print(f"あなた：{player}　/　CPU：{cpu}")

        result = judge(player, cpu)
        if result == "あなたの勝ち":
            wins += 1
        elif result == "あなたの負け":
            losses += 1
        else:
            draws += 1

        print(f"⇒ 結果：{result}")
        print(f"現在のスコア　勝ち:{wins}　負け:{losses}　あいこ:{draws}")

    print("\n遊んでくれてありがとう！最終スコア："
          f"勝ち:{wins}　負け:{losses}　あいこ:{draws}")
    if wins > losses:
        print("今日はあなたの勝ち越し！🎉")
    elif wins < losses:
        print("今日はCPUの勝ち越し…また挑戦してね！💪")
    else:
        print("今日はイーブン！いい勝負でした✨")

if __name__ == "__main__":
    main()
