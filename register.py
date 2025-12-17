import streamlit as st
import sqlite3
import pandas as pd

conn = sqlite3.connect("users.db",check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS users
(username text primary key,password text Not Null)""")
conn.commit()

menu = ["Register","Login"]
choice = st.sidebar.selectbox("Menu",menu)
if choice=="Register":
    username = st.text_input("User Name")
    password = st.text_input("Password",type="password")
    if st.button("Register"):
        cursor.execute("""INSERT INTO users(username,password)
VALUES(?,?)""",(username,password))
        st.success("Registered Successfully")
        st.snow()
        conn.commit()
if choice=="Login":
    name = st.text_input("UserName")
    password = st.text_input("Password",type="password")
    if st.button("Login"):
        cursor.execute("""SELECT * FROM users WHERE
        username=? AND password=?""",(name,password))
        result = cursor.fetchone()
        if result:
            st.success("Valid User")
            st.snow()
        else:
            st.error("Invalid User")
