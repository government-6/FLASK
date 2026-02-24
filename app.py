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
    # get user inputs from the form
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
    # define sql to insert product
    sql = "insert into product_details(product_name, product_cost, product_description, product_photo) values(%s , %s , %s , %s)"
    # define data
    data = (product_name, product_cost, product_description, filename)
    #execute query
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
    # step 7 : fetch all products
    allproducts=cursor.fetchall()

    return jsonify(allproducts)

# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth
 
@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"
 
        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))
 
        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']
 
        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')
 
        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }
 
        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }
 
        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL
 
        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})









# run the app 
app.run(debug=True)