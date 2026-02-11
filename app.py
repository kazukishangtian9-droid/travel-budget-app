from flask import Flask, render_template, request

app = Flask(__name__)

# 出費データを保存するリスト
expenses = []

@app.route("/")
def index():
    selected_category = request.args.get("category")

    # フィルター処理
    if selected_category:
        filtered = [item for item in expenses if item["category"] == selected_category]
    else:
        filtered = expenses

    # 表示中データの合計
    total = sum(item["amount"] for item in filtered)

    # ジャンル別合計
    category_totals = {}
    for item in expenses:
        cat = item["category"]
        category_totals[cat] = category_totals.get(cat, 0) + item["amount"]

    return render_template(
        "index.html",
        expenses=filtered,
        total=total,
        selected_category=selected_category,
        category_totals=category_totals
    )

@app.route("/add", methods=["POST"])
def add():
    amount = int(request.form["amount"])
    date = request.form["date"]
    memo = request.form["memo"]
    category = request.form["category"]

    expenses.append({
        "amount": amount,
        "date": date,
        "memo": memo,
        "category": category
    })

    return index()

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(expenses):
        expenses.pop(index)
    return index()

if __name__ == "__main__":
    app.run(debug=True)