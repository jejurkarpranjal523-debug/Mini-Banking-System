import hashlib
from database import cursor, conn

def hash_pwd(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

def signup(user, pwd):
    cursor.execute("INSERT INTO users VALUES (?, ?)", (user, hash_pwd(pwd)))
    conn.commit()

def login(user, pwd):
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", 
                   (user, hash_pwd(pwd)))
    return cursor.fetchone()