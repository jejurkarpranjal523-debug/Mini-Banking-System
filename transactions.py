from database import cursor, conn

def deposit(user, amount):
    cursor.execute("INSERT INTO transactions VALUES (?, ?, ?)", (user, "Deposit", amount))
    conn.commit()

def withdraw(user, amount):
    cursor.execute("INSERT INTO transactions VALUES (?, ?, ?)", (user, "Withdraw", amount))
    conn.commit()

def get_balance(user):
    cursor.execute("SELECT type, amount FROM transactions WHERE username=?", (user,))
    data = cursor.fetchall()

    balance = 0
    for t, amt in data:
        if t in ["Deposit", "Transfer In"]:
            balance += amt
        else:
            balance -= amt
    return balance

def get_history(user):
    cursor.execute("SELECT * FROM transactions WHERE username=?", (user,))
    return cursor.fetchall()

# 🔥 Transfer Feature
def transfer(sender, receiver, amount):
    bal = get_balance(sender)

    if bal >= amount:
        cursor.execute("INSERT INTO transactions VALUES (?, ?, ?)", (sender, "Transfer Out", amount))
        cursor.execute("INSERT INTO transactions VALUES (?, ?, ?)", (receiver, "Transfer In", amount))
        conn.commit()
        return True
    return False