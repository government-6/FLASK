# import flask 
from flask import *

# initialize the app 
app = Flask(__name__)

# define your route/endpoint
@app.route("/api/home")
# define a function 
def home() :
    return  jsonify({"message" : "welcome to home"})

# products
@app.route("/api/products")
# define a function 
def products() :
    return jsonify({ "message" : "welcome to products"})

# services
@app.route("/api/services")
# define a function 
def services():
    return jsonify({"message" : "welcome to services"})

# contact
@app.route("/api/contact")
# define a function 
def contact() :
    return jsonify({"message" : "welcome to contact"})
    
# shopping
@app.route("/api/shopping")
# define a function 
def shopping() :
    return jsonify({"message" : "welcome to shopping"})

# groceries
@app.route("/api/groceries")
# define a function 
def groceries() :
    return jsonify({"message" : "welcome to groceries"})

@app.route("/api/addition" , methods=["POST"])
def add():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)+int(num2)

    return jsonify({"sum" : answer})

@app.route("/api/subtraction" , methods=["POST"])
def subtract():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)-int(num2)

    return jsonify({"difference" : answer})

@app.route("/api/multiplication" , methods=["POST"])
def multiply():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)*int(num2)

    return jsonify({"product" : answer})


@app.route("/api/division" , methods=["POST"])
def division():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)/ int(num2)

    return jsonify({"divide" : answer})


@app.route("/api/interest" , methods=["POST"])
def interest():
    principal=request.form["principal"]
    rate=request.form["rate"]
    time=request.form["time"]
    answer=int(principal)*int(rate)*int(time) /100

    return jsonify({"interest" : answer})












# run the app 
app.run(debug=True)



