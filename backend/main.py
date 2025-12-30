from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from backend.db import get_connection
from fastapi.middleware.cors import CORSMiddleware # Import this 

app = FastAPI()
     
   # Add this CORS middleware section
origins = [
      "http://192.168.222.74:3080",
      
   ]
   
app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
       allow_headers=["*"],
    )
   
   
app.mount("/static", StaticFiles(directory="frontend"), name="static")
   
# Templates folder
templates = Jinja2Templates(directory="frontend")

# --------------------- Login Page ---------------------
@app.get("/", response_class=HTMLResponse)
def get_login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "message": ""})

@app.post("/", response_class=HTMLResponse)
def post_login(request: Request, username: str = Form(...), password: str = Form(...)):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user:
        response = RedirectResponse(url="/home", status_code=302)
        response.set_cookie(key="username", value=username)
        return response
    else:
        return templates.TemplateResponse("login.html", {"request": request, "message": "Invalid username or password!"})

# --------------------- Home Page ---------------------
@app.get("/home", response_class=HTMLResponse)
def home(request: Request):
    username = request.cookies.get("username")
    if not username:
        return RedirectResponse(url="/")
    return templates.TemplateResponse("home.html", {"request": request, "username": username})

# --------------------- Logout ---------------------
@app.get("/logout")
def logout():
    response = RedirectResponse(url="/")
    response.delete_cookie("username")
    return response
