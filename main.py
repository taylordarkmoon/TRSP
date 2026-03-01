from fastapi import FastAPI
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
from fastapi.responses import FileResponse
from models import User, UUser, CheckAgeUser, Feedback

# Задание 1.1
# my_app= FastAPI()

app = FastAPI()

feadback_list: list = []

# Задание 1.1
# @my_app.get("/")
# def read_root():
#     return {"message": "Авторелоад действительно работает"}

#Задание 1.2
@app.get("/", response_class = FileResponse)
def return_html():
        file_path = "./index.html"
        return "./index.html"

# Задание 1.3*
@app.post("/calculate")
def sum(num1: int, num2: int):
    return {"result": num1 + num2 }

# Задание 1.4
@app.get("/users")
def user():
    user = User(name="Ваше Имя и Фамилия", id= 1)
    return user

@app.post("/user")
def user_age(user: UUser):

    check_age = is_adult(user.age)
    check = CheckAgeUser(name=user.name, age=user.age, is_adult=check_age)
    return check

def is_adult(age: int) -> bool:
     if age > 17: 
          return True
     return False

# @app.post("/feedback")
# def feedback(data: Feedback):

#     feadback_list.append(data)

#     return { "message": f"Feedback received. Thank you, {data.name}." }


@app.post("/feedback")
def feedback(data: Feedback):
    check = Feedback(name=data.name, message=data.message)

    feadback_list.append(data)
    print(feadback_list)

    return { "message": f"Спасибо, {data.name}! Ваш отзывсохранён."}
