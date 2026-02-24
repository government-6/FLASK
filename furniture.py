# import flask 
from flask import *

import pymysql
import os 
#initialize the app
app = Flask(__name__)


# step 1 .Configure the upload folder
app.config["UPLOAD_FOLDER"]= "static/images"




# define your route/endpoint
@app.route("/api/signup" , methods=["POST"])



# define function to signup
def signup() :
    # get user inputs from the form 
    username =request.form["username"]
    email = request.form["email"]
    phone = request.form["phone"]
    password = request.form["password"]

    # print the user info in terminal 
    print("our username is" , username)
    print("our email is" , email)
    print("our password is" , password)
    print("our phone is" , phone)


    # establish connection to database
    connection = pymysql.connect(host="localhost" , user="root" , password="" , database="higgssokogarden")

    # define your cursor
    cursor= connection.cursor() 

    # define sql to insert
    sql ="insert into users(username, email, password, phone)  values(%s , %s , %s , %s)"

    # define your data 
    # NB: its the user inouts from step 3 
    data=(username, email, password, phone)


    # execute/run query
    cursor.execute(sql, data)

    # commit/ save changes
    connection.commit()

    # return a response to the user 
    return jsonify({ "message" : "Signup successful"})


# signin/login
@app.route("/api/signin" , methods=["POST"])
def signin() :
    # get  return jsonify({ "message" : "Signup successful"})
# user inputs from the form
    email = request.form["email"]
    password = request.form["password"]
    #connect to database
    connection = pymysql.connect(host="localhost" , user = "root" , password = "" , database= "higgssokogarden")
    #define cursor
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    #define sql to select user with email and password
    sql = "select * from users where email = %s and password = %s"
    #define data
    data = (email, password)
    #execute query
    cursor.execute(sql, data)
    #check if user exists
    if cursor.rowcount == 0:
        return jsonify({"message" : "login failed"})
    else:
        user = cursor.fetchone()
        return jsonify({"message" : "login success" , "user" : user})
# add products
@app.route("/api/addproduct" , methods=["POST"])
def addproduct() :
    # get user information from database
    product_name = request.form["product_name"]
    product_cost = request.form["product_cost"]
    product_description = request.form["product_description"]
    product_photo = request.files["product_photo"]

    # step 2: Get file name 
    filename =  product_photo.filename 

    # step 3: specify where image will be saved 
    photopath= os.path.join(app.config["UPLOAD_FOLDER"], filename)

    # step 4 : save the photo 
    product_photo.save(photopath)


    # establish connection with database
    connection = pymysql.connect(host="localhost" , user="root" , password= "" , database="higgssokogarden")
    # define cursor
    cursor = connection.cursor()
    

    sql = "insert into product_details(product_name, product_cost, product_description, product_photo) values(%s , %s , %s , %s)"
    # define data
    data = (product_name, product_cost, product_description, filename)
 
    #execute queryfurniture_id = request.form["furniture_id"]
    cursor.execute(sql, data)
    # save changes
    connection.commit()
    # return response to user
    return jsonify({"message" : "product added successfully"})


# get/ fetch products
# step 1 : Define your route/endpoint 
@app.route("/api/getproducts")

# step 2 : Define your function 
def getproducts ():
    # step 3 : connection to database 
    connection= pymysql.connect(host="localhost" , user="root" , database="higgssokogarden" , password="")
    # step 4 : define the cursor
    cursor= connection.cursor(pymysql.cursors.DictCursor)
    # step 5 : Define sql to connnect
    sql = "select * from product_details"
    # step 6 : execute/run query 
    cursor.execute(sql)
    # step 7 : fetch all productsfurniture_id = request.form["furniture_id"]
    allproducts=cursor.fetchall()

    return jsonify(allproducts)

# step 1 : define the route
@app.route ("/api/furniture" , methods = ["POST"])
# step 2 : define sql function
def furniture():
    # step 3 : Get user inputs from form
    furniture_name = request.form["furniture_name"]
    furniture_brand = request.form["furniture_brand"]
    furniture_material = request.form["furniture_material"]
    furniture_dimensions = request.form["furniture_dimensions"]
    furniture_weight = request.form["furniture_weight"]
    furniture_color = request.form["furniture_color"]
    furniture_price = request.form["furniture_price"]
    furniture_stock = request.form["furniture_stock"]
    furniture_photo = request.files["furniture_photo"]

    # step 4 : establish connection with database
    connection= pymysql.connect(host="localhost" , database="higgssokogarden", password="", user="root" )

    # step 5 : define your cursor 
    cursor= connection.cursor()
    # step 6 : sql to insert
    sql ="insert into furniture(furniture_name , furniture_brand , furniture_material , furniture_dimensions , furniture_weight , furniture_color, furniture_price, furniture_stock , furniture_photo)  values(%s , %s , %s , %s , %s , %s, %s, %s, %s)"
    # step 7 : define data 
    data = (furniture_name , furniture_brand , furniture_material , furniture_dimensions , furniture_weight , furniture_color , furniture_price, furniture_stock, furniture_photo.filename)
    # step 8: execute/run query
    cursor.execute(sql, data)
    # step 9 :save changes
    connection.commit()
    return jsonify({"message" : "furniture added"})



# getfurniture
@app.route("/api/getfurniture")
def getfurniture():
    # step 1 : connection to database 
    connection= pymysql.connect(host="localhost" , user="root" , database="higgssokogarden" , password="")
    # step 2 : define the cursor
    cursor= connection.cursor(pymysql.cursors.DictCursor)
    # step 3 : Define sql to connnect
    sql = "select * from furniture"
    # step 4 : execute/run query 
    cursor.execute(sql)
    # step 5 : fetch all furniture
    allfurniture=cursor.fetchall()

    return jsonify(allfurniture)
# run the app 
app.run(debug=True)