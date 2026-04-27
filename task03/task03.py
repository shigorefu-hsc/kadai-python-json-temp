import json

with open('students.json', 'r', ) as f:
    data = json.load(f)

# TODO 1: students.json を読み込む
students = []

# TODO 2: 点数を入力する
score = input("点数を入力してください: ")

# TODO 3: 条件に合う学生を抽出する
# ヒント:
# 条件に合う学生をリストに追加するには append() を使う
# 例: filtered.append(student)
filtered = []

# TODO 4: score_filter.json に保存する
# ヒント:
# JSONファイルに保存するには json.dump() を使う
# 例: json.dump(filtered, f, ensure_ascii=False, indent=4)
