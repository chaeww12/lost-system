from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE_NAME = "lost.txt"

# 메인 화면
@app.route("/")
def home():

    items = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:

            for line in file:

                data = line.strip().split("|")

                if len(data) == 5:

                    items.append({
                        "name": data[0],
                        "place": data[1],
                        "date": data[2],
                        "feature": data[3],
                        "storage": data[4]
                    })

    except:
        pass

    return render_template("index.html", items=items)

# 등록 기능
@app.route("/add", methods=["POST"])
def add():

    name = request.form["name"]
    place = request.form["place"]
    date = request.form["date"]
    feature = request.form["feature"]
    storage = request.form["storage"]

    with open(FILE_NAME, "a", encoding="utf-8") as file:

        file.write(
            f"{name}|{place}|{date}|{feature}|{storage}\n"
        )

    return redirect("/")

# 검색 기능
@app.route("/search", methods=["POST"])
def search():

    keyword = request.form["keyword"]

    items = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:

            for line in file:

                data = line.strip().split("|")

                if keyword in line:

                    items.append({
                        "name": data[0],
                        "place": data[1],
                        "date": data[2],
                        "feature": data[3],
                        "storage": data[4]
                    })

    except:
        pass

    return render_template("index.html", items=items)

# 삭제 기능
@app.route("/delete/<name>")
def delete(name):

    password = request.args.get("password")

    if password != "1234":
        return "관리자 비밀번호 오류!"

    lines = []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        lines = file.readlines()

    with open(FILE_NAME, "w", encoding="utf-8") as file:

        for line in lines:

            if not line.startswith(name + "|"):
                file.write(line)

    return redirect("/")

app.run(debug=True)