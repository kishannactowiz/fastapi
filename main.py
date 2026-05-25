from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from db import conn, cursor

app = FastAPI()

class User(BaseModel):
    username: str
    password: str = Field(min_length=5)
    age: int = Field(gt=0)
    mobile_no: str = Field(min_length=10, max_length=10)
    gender: str
    email: str | None = None


class LoginUser(BaseModel):
    username: str
    password: str

# register
@app.post("/register")
def register(user: User):

    cursor.execute(
        """
        SELECT username FROM users
        WHERE username = %s
        """,
        (user.username,)
    )
    existing_user = cursor.fetchone()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    cursor.execute(
        """
        INSERT INTO users(
            username,
            password,
            age,
            mobile_no,
            gender,
            email
        )
        VALUES(%s, %s, %s, %s, %s, %s)
        """,
        (
            user.username,
            user.password,
            user.age,
            user.mobile_no,
            user.gender,
            user.email
        )
    )
    conn.commit()
    return {
        "message": "User created"
    }

# login
@app.post("/login")
def login(user: LoginUser):

    cursor.execute(
        """
        SELECT id FROM users
        WHERE username = %s AND password = %s
        """,
        (
            user.username,
            user.password
        )
    )
    found_user = cursor.fetchone()
    if found_user:
        return {
            "message": "Login successful",
            "user_id": found_user[0]
        }
    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )
# get all users details
@app.get("/users")
def get_users():

    cursor.execute(
        """
        SELECT
            id,
            username,
            age,
            mobile_no,
            gender,
            email
        FROM users
        """
    )
    users = cursor.fetchall()
    return {
        "users": users
    }

# get user one details
@app.get("/users/{id}")
def get_user(id: int):

    cursor.execute(
        """
        SELECT
            id,
            username,
            age,
            mobile_no,
            gender,
            email
        FROM users
        WHERE id = %s
        """,
        (id,)
    )
    user = cursor.fetchone()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return user

# update
@app.put("/users/{id}")
def update_user(id: int, user: User):

    cursor.execute(
        """
        SELECT * FROM users WHERE id = %s
        """,(id,)
    )

    existing = cursor.fetchone()
    if not existing:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    cursor.execute(
        """
        UPDATE users
        SET
            username = %s,
            password = %s,
            age = %s,
            mobile_no = %s,
            gender = %s,
            email = %s
        WHERE id = %s
        """,
        (
            user.username,
            user.password,
            user.age,
            user.mobile_no,
            user.gender,
            user.email,
            id
        )
    )
    conn.commit()
    return {
        "message": "User updated"
    }
# delete
@app.delete("/users/{id}")
def delete_user(id: int):

    cursor.execute(
        """
        SELECT * FROM users
        WHERE id = %s
        """,(id,)
    )
    user = cursor.fetchone()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    cursor.execute(
        """
        DELETE FROM users
        WHERE id = %s
        """,
        (id,)
    )
    conn.commit()
    return {
        "message": "User deleted"
    }



















# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel, Field

# app = FastAPI()

# # Model
# class User(BaseModel):
#     username: str
#     password: str = Field(min_length=5)
#     age: int 
#     mobile_no: str = Field(
#         min_length=10,
#         max_length=10
#     )
#     gender: str
#     email: str | None = None

# class LoginUser(BaseModel):

#     username: str
#     password: str

# # Temporary Storage
# users = []
# current_id = 1


# # Register User

# @app.post("/register")
# def register(user: User):

#     global current_id

#     # duplicate username check
#     for u in users:
#         if u["username"] == user.username:

#             raise HTTPException(
#                 status_code=400,
#                 detail="Username already exists"
#             )
#     new_user = {
#         "id": current_id,
#         "username": user.username,
#         "password": user.password,
#         "age": user.age,
#         "mobile_no": user.mobile_no,
#         "gender": user.gender,
#         "email": user.email
#     }
#     users.append(new_user)
#     current_id += 1
#     return {
#         "message": "User created",
#         "user": new_user
#     }
# # Login

# @app.post("/login")
# def login(user: LoginUser):
#     for u in users:
#         if (
#             u["username"] == user.username
#             and
#             u["password"] == user.password
#         ):
#             return {
#                 "message":
#                 "Login successful",
#                 "user_id":u["id"]
#             }
#     raise HTTPException(
#         status_code=401,
#         detail="Invalid username or password"
#     )

# # Get All Users

# @app.get("/users")
# def get_users():

#     safe_users = []

#     for user in users:

#         safe_users.append({

#             "id":user["id"],

#             "username":user["username"],

#             "age":user["age"],

#             "mobile_no":user["mobile_no"],

#             "gender":user["gender"],

#             "email":user["email"]
#         })
#     return {
#         "users":
#         safe_users
#     }
# # Get One User by ID

# @app.get("/users/{id}")
# def get_user(id: int):
#     for user in users:
#         if user["id"] == id:
#             return {
#                 "id":user["id"],
#                 "username":user["username"],
#                 "age":user["age"],
#                 "mobile_no":user["mobile_no"],
#                 "gender":user["gender"],
#                 "email":user["email"]
#             }

#     raise HTTPException(
#         status_code=404,
#         detail="User not found"
#     )


# # Update User

# @app.put("/users/{id}")
# def update_user(
#         id: int,
#         updated_user: User
# ):
#     for user in users:
#         if user["id"] == id:
#             user["username"] = (updated_user.username)
#             user["password"] = (updated_user.password)
#             user["age"] = (updated_user.age )
#             user["mobile_no"] = (updated_user.mobile_no)
#             user["gender"] = (updated_user.gender)
#             user["email"] = (updated_user.email)
#             return {
#                 "message":
#                 "User updated",
#                 "user":user
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="User not found"
#     )
# # Delete User

# @app.delete("/users/{id}")
# def delete_user(id: int):
#     for user in users:
#         if user["id"] == id:
#             users.remove(user)
#             return {
#                 "message":
#                 "User deleted"
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="User not found"
#     )

















# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel, Field

# app = FastAPI()

# #user model
# class User(BaseModel):
#     username:str
#     password: str= Field(min_length = 5)

# users = []

# @app.post("/register")
# def register(user:User):
    
#     for u in users:
#         if u["username"]==user.username:
#             raise HTTPException(
#                 status_code= 400,
#                 detail = "Username already exists"
#             )

#     users.append({
#         "username":user.username,
#         "password":user.password
#     })
#     return {
#         "message": "user created"
#     }

# @app.get("/users")
# def get_users():

#     return {
#         "users":users
#     }

# @app.get("/user")
# def get(username: str):
#     for user in users:
#         if user["username"] == username:
#             return {
#                 "usernaem":user["username"]
#             }
#     raise HTTPException(
#         status_code=404,
#         detail= "user not found"
#     )

# @app.post("/login")
# def login(user: User):
#     for u in users:

#         if (u["username"] == user.username
#         and 
#         u["password"] == user.password
#         ):
#             return{
#                 "message":"Login Successful"
#             }
#         raise HTTPException(
#             status_code=401,
#             detail = "Invalid usernameor password"
#         )

# @app.delete("/users/{username}")
# def delete_user(username):
#     for u in users:
#         if u["username"] == username:
#             users.remove(u)

#             return{
#                 "message": "user deleted"
#             }
#     raise HTTPException(
#         status_code= 404,
#         detail = "user not found"
#     )

# @app.get("/users")
# def get_users():

#     return {
#         "users":users
#     }

# @app.put("/users/{username}")
# def update_user(
#     username: str,
#     updated_user: User
# ):
#     for user in users:
#         if user["username"] == username:
#             user["password"] = updated_user.password

#             return {
#                 "message": "Password updated",
#                 "user":user
#             }
#     raise HTTPException(
#         status_code=404,
#         detail="User not found"
#     )

# # unique id genetate 

# # user detials 

# # update 

# # delete unique id ke hisab se 