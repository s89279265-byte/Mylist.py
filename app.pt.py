from flask import Flask, render_template, request, redirect, url_for
from my_list import my_list 

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    items_with_count = {}
    for item in my_list:
        items_with_count[item] = items_with_count.get(item, 0) + 1
    return render_template("index.html", items=items_with_count, error=None)

@app.route("/add", methods=["POST"])
def add_item():
    item = request.form.get("item", "").strip()
    if len(item) < 3:
        error = "العنصر مرفوض: أقل من 3 حروف"
        return render_template("index.html", items=get_items_with_count(), error=error)
    elif "product" not in item.lower():
        error = "العنصر مرفوض: يجب أن يحتوي على كلمة 'product'"
        return render_template("index.html", items=get_items_with_count(), error=error)
    else:
        my_list.append(item)
        return redirect(url_for("home"))

@app.route("/remove", methods=["POST"])
def remove_item():
    item = request.form.get("item", "").strip()
    if item in my_list:
        my_list.remove(item)
    return redirect(url_for("home"))

def get_items_with_count():
    items_with_count = {}
    for item in my_list:
        items_with_count[item] = items_with_count.get(item, 0) + 1
    return items_with_count

if __name__ == "__main__":
    print(">>> Flask server starting...")
    app.run(debug=True)







