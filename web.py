import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"].strip()
    if todo:
        todos.append(todo + "\n")
        functions.write_todos(todos)
    st.session_state["new_todo"] = ""

st.title("My To-Do App")
st.subheader("This is my to-do app.")
st.write("This app is to increase your productivity.")


for todo in todos:
    todo_clean = todo.strip()
    checkbox = st.checkbox(todo_clean, key=todo_clean)

    if checkbox:
        todos.remove(todo)
        functions.write_todos(todos)
        st.rerun()


st.text_input(label="", placeholder="Add new todo...", on_change=add_todo, key="new_todo")