
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

expenses = []
amounts = []
categories = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "")
        category = request.form.get("category", "Other")

        try:
            amount = float(amount)
            if name and amount > 0:
                expenses.append(name)
                amounts.append(amount)
                categories.append(category)
        except ValueError:
            pass

        return redirect("/")

    search = request.args.get("search", "").strip().lower()

    transactions = []
    for i in range(len(expenses)):
        transactions.append({
            "index": i,
            "name": expenses[i],
            "amount": amounts[i],
            "category": categories[i]
        })

    filtered = [
        item for item in transactions
        if search in item["name"].lower()
        or search in item["category"].lower()
    ]

    total = sum(amounts)

    category_totals = {}
    for i in range(len(categories)):
        category_totals[categories[i]] = (
            category_totals.get(categories[i], 0) + amounts[i]
        )

    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>Expense Tracker</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        * {
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
        }

        body {
            margin: 0;
            background: #f5f6fc;
            color: #25243a;
        }

        .container {
            max-width: 1100px;
            margin: auto;
            padding: 35px 25px;
        }

        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
        }

        h1 {
            margin: 0;
            font-size: 28px;
        }

        .subtitle {
            color: #88889b;
            margin-top: 6px;
        }

        .logo {
            background: #6c5ce7;
            color: white;
            padding: 12px 16px;
            border-radius: 13px;
            font-weight: bold;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 18px;
            margin-bottom: 25px;
        }

        .card {
            background: white;
            padding: 22px;
            border-radius: 16px;
            box-shadow: 0 5px 20px #25243a08;
        }

        .card p {
            color: #88889b;
            margin: 0 0 12px;
        }

        .card h2 {
            margin: 0;
            font-size: 25px;
        }

        .main {
            display: grid;
            grid-template-columns: 0.9fr 1.5fr;
            gap: 20px;
        }

        h3 {
            margin-top: 0;
        }

        input, select {
            width: 100%;
            padding: 13px;
            margin: 8px 0 15px;
            border: 1px solid #e4e4ee;
            border-radius: 9px;
            outline: none;
            background: #fafaff;
        }

        input:focus, select:focus {
            border-color: #6c5ce7;
        }

        button {
            width: 100%;
            padding: 13px;
            border: none;
            background: #6c5ce7;
            color: white;
            border-radius: 9px;
            font-size: 15px;
            font-weight: bold;
            cursor: pointer;
        }

        button:hover {
            background: #5747d1;
        }

        .search {
            display: flex;
            gap: 8px;
        }

        .search input {
            flex: 1;
            min-width: 0;
        }

        .search button {
            width: auto;
            margin: 8px 0 15px;
            padding: 0 18px;
        }

        .expense {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            padding: 15px 0;
            border-bottom: 1px solid #eeeef4;
        }

        .expense-name {
            font-weight: 600;
        }

        .tag {
            display: inline-block;
            font-size: 12px;
            color: #6655d9;
            background: #eeeaff;
            padding: 5px 9px;
            border-radius: 20px;
            margin-top: 5px;
        }

        .price {
            font-weight: bold;
            white-space: nowrap;
        }

        .delete {
            color: #e05252;
            text-decoration: none;
            font-size: 13px;
            margin-left: 8px;
        }

        .category-row {
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            color: #66667b;
            border-bottom: 1px solid #f0f0f5;
        }

        .empty {
            text-align: center;
            color: #999;
            padding: 30px 0;
        }

        @media (max-width: 750px) {
            .stats, .main {
                grid-template-columns: 1fr;
            }

            header {
                align-items: flex-start;
            }

            .container {
                padding: 22px 15px;
            }
        }
    </style>
</head>

<body>
<div class="container">

    <header>
        <div>
            <h1>Expense Tracker</h1>
            <div class="subtitle">Manage your daily expenses easily.</div>
        </div>
        <div class="logo">ET</div>
    </header>

    <section class="stats">
        <div class="card">
            <p>Total Expenses</p>
            <h2>₹{{ "%.2f"|format(total) }}</h2>
        </div>

        <div class="card">
            <p>Transactions</p>
            <h2>{{ expenses|length }}</h2>
        </div>

        <div class="card">
            <p>Categories Used</p>
            <h2>{{ category_totals|length }}</h2>
        </div>
    </section>

    <section class="main">

        <div>
            <div class="card">
                <h3>+ Add Expense</h3>

                <form method="POST">
                    <label>Expense Name</label>
                    <input type="text" name="name"
                           placeholder="Eg: Lunch" required>

                    <label>Amount (₹)</label>
                    <input type="number" name="amount"
                           placeholder="Enter amount"
                           min="0.01" step="0.01" required>

                    <label>Category</label>
                    <select name="category">
                        <option>Food</option>
                        <option>Travel</option>
                        <option>Shopping</option>
                        <option>Other</option>
                    </select>

                    <button type="submit">Add Expense</button>
                </form>
            </div>

            <div class="card" style="margin-top:20px">
                <h3>Category Summary</h3>

                {% for category, value in category_totals.items() %}
                    <div class="category-row">
                        <span>{{ category }}</span>
                        <strong>₹{{ "%.2f"|format(value) }}</strong>
                    </div>
                {% else %}
                    <p class="empty">No expenses added yet.</p>
                {% endfor %}
            </div>
        </div>

        <div class="card">
            <h3>Expense History</h3>

            <form method="GET" class="search">
                <input type="text" name="search"
                       placeholder="Search expenses..."
                       value="{{ search }}">
                <button type="submit">Search</button>
            </form>

            {% for item in filtered %}
                <div class="expense">
                    <div>
                        <div class="expense-name">
                            {{ item.name }}
                        </div>
                        <span class="tag">{{ item.category }}</span>
                    </div>

                    <div>
                        <span class="price">
                            ₹{{ "%.2f"|format(item.amount) }}
                        </span>
                        <a class="delete"
                           href="/delete/{{ item.index }}">Delete</a>
                    </div>
                </div>
            {% else %}
                <p class="empty">No expenses found.</p>
            {% endfor %}
        </div>

    </section>
</div>
</body>
</html>
    """,
    expenses=expenses,
    filtered=filtered,
    total=total,
    category_totals=category_totals,
    search=search
    )


@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(expenses):
        expenses.pop(index)
        amounts.pop(index)
        categories.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
