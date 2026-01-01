import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="assiya2006",   # إلا عندك password ديريه
)

print("Connexion réussie 🎉")