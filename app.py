
from flask import Flask, request, redirect

app = Flask(__name__)

expenses = []
amounts = []
categories = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name")
        amount = float(request.form.get("amount"))
        category = request.form.get("category")

        expenses.append(name)
        amounts.append(amount)
        categories.append(category)

        return redirect("/")

    search = request.args.get("search", "").lower()

    items = ""

    for i in range(len(expenses)):

        if search in expenses[i].lower():

            items += f"<li>{expenses[i]} - Rs.{amounts[i]} - {categories[i]} <a href='/delete/{i}'>Delete</a></li>"

    total = sum(amounts)

    return f"""
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px;">

        <h1>Expense Tracker</h1>

        <form method="post">
            <input name="name" placeholder="Expense Name" required>
            <input name="amount" type="number" step="0.01" placeholder="Amount" required>

            <select name="category" required>
                <option value="">Select Category</option>
                <option>Food</option>
                <option>Travel</option>
                <option>Shopping</option>
                <option>Other</option>
            </select>

            <button type="submit">Add Expense</button>
        </form>

        <h2>Search Expenses</h2>

        <form method="get">
            <input name="search" placeholder="Search expense name" value="{search}">
            <button type="submit">Search</button>
        </form>

        <h2>My Expenses</h2>

        <ul>{items}</ul>

        <h2>Total Expense: Rs.{total}</h2>

    </body>
    </html>
    """

@app.route("/delete/<int:index>")
def delete(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)
        amounts.pop(index)
        categories.pop(index)

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
