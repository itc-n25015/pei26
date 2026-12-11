
# 学生情報を入力する
student = input("学生番号: ")
score = int(input("点数: "))
absence = int(input("欠席回数: "))
report = input("課題を提出しましたか(y/n): ")

# 点数を判定する
result = "合格" if score >= 60 else "不合格"

# 出席状況を判定する
attendance = "出席OK" if absence <= 3 else "出席不足"

# 課題提出状況を判定する
submission = "提出済み" if report == "y" else "未提出"

# 判定結果を表示する
print(f"学生番号{student}のテスト結果は{result}、出席状況は{attendance}、レポートは{submission}です。")
