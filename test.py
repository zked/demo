from re import S
import flask
from flask import request, jsonify, render_template, redirect, url_for, session, json 
import newrelic.agent # Importing New Relic Agent
import logging, time, requests

# NEW_RELIC_CONFIG_FILE=newrelic.ini newrelic-admin run-program python3 cars.py
# http://127.0.0.1:5000/login

#comment it
app = flask.Flask(__name__)
app.secret_key = 'my_secret'
app.config["DEBUG"] = True



# Create a dictionary to keep the data 
members = [
    {
        'id': 0,
        'brand': 'Nissan',
        'model': 'Leaf 40KW',
        'range': '240',
    },
    {
        'id': 1,
        'brand': 'Nissan',
        'model': 'Leaf 60KW',
        'range': '340',
    },
    {
        'id': 2,
        'brand': 'Tesla',
        'model': 'Model S',
        'range': '600',
    },
    {
        'id': 3,
        'brand': 'Tesla',
        'model': 'Model 3',
        'range': '429',
    },
    {
        'id': 4,
        'brand': 'Tesla',
        'model': 'Model X',
        'range': '558',
    },
    {
        'id': 5,
        'brand': 'Volvo',
        'model': 'exc40',
        'range': '420',
    },
]

#user = {"username": "demo", "password": "1234"}
user = ["demo", "erkin", "ekucuk@newrelic.com", "johndoe@gmail.com", "tekdabancadadas@hotmail.com"]
passwd = "1234"


# Route for handling the login page logic
@app.route('/login', methods = ['POST', 'GET'])
def login():
    logging.basicConfig(level=logging.DEBUG)
    if(request.method == 'POST'):
        username = request.form.get('username')
        password = request.form.get('password')
        global url_arr
        url_arr=[]
        url_arr.append(request.url)   
        #print("aaaa"+username)
        print("bbbb")
        print(request.url)
        print("bbbbb")
        #print(username in user)
        if username in user and password == passwd and username != 'demo':
            
            session['user'] = username
            print (session)
            logging.debug("User logged debug")
            logging.info("User logged info")
            logging.error("User logged error")
            return redirect('/api/v1/cars/all')
        else:

            return redirect('/api/v1/cars?id=1')
            

        return "<h1>Wrong username or password</h1>"    #if the username or password does not matches 

    return render_template("login.html")


@app.route('/', methods=['GET'])
def home():
    return "This is a test API"

##################################
@app.route('/api/v1/cars/all')
def api_all():
    #print("------")
    #print(session)
    #print(session['user'])
    #print(user)
    #print("------")
    #THIS SECTION SENDS A METRIC USING METRIC API
    newrelic.agent.record_custom_metric('Custom/current_year', 2020, application=None)
    url = "https://metric-api.newrelic.com/metric/v1"
    headers = {
        "Content-Type": "application/json",
        "Api-Key": "7f43f3e37b7bed62ea32dd0a8f74a93c1903NRAL",  # Replace "xxx" with your actual API key
    }

    data = [
        {
            "metrics": [
                {
                    "name": "metric_api_demo_python",
                    "type": "gauge",
                    "value": 2.3,
                    "timestamp": int(time.time()),  # Set timestamp to current epoch time
                    "attributes": {"host.name": "dev.server.com"},
                }
            ]
        }
    ]

    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        print("API call successful!")
        print("Response:", response.text)
    except requests.exceptions.RequestException as e:
        print("API call failed:", e)
    #THIS SECTION SENDS A METRIC USING METRIC API
    
    if('user' in session and session['user'] in user):
        newrelic.agent.add_custom_parameter('car_user', session['user'])  #ADD CUSTOM PARAMETER

        url_arr.append(request.url)
        print(url_arr)
        if (url_arr ==  ['http://127.0.0.1:5000/login', 'http://127.0.0.1:5000/api/v1/cars/all']):
            newrelic.agent.record_custom_event('user_category', {'category' : 1, 'car_user2' : session['user']}) #SEND CUSTOM EVENT
            newrelic.agent.record_custom_event("MLModelPredictions", {
        "model.id" : "WebBot",
        "model.version" : "1.12",
        "score" : 0.12,
        "enrollment": 0.25,
        "list": ['1','2']
   })
        return jsonify(members)
    return '<h1>You are not logged in.</h1>'  #if the user is not in the session
    #here we are checking whether the user is logged in or not

##################################

@app.route('/api/v1/cars', methods=['GET'])
def api_id(): # /api/v1/cars?id=1
    if('user' in session and session['user'] in user):
        if 'id' in request.args: # request.args returns a dictionary
            id = int(request.args['id'])
            #print(request.args)
            #print(request.args['id'])
            #print (session)
            logging.debug("User logged in")
            url_arr.append(request.url)
            print(url_arr)
            newrelic.agent.add_custom_parameter('car_id', id) # Sending id as a New Relic attribute called member_id.
            if (url_arr ==  ['http://127.0.0.1:5000/login', 'http://127.0.0.1:5000/api/v1/cars?id=1']):
                newrelic.agent.record_custom_event('user_category', {'category' : 2, 'car_user2' : session['user']})
        else:
            return "Error. Type correctly."
    
    results =[]

    for member in members:
        if member['id'] == id:
            results.append(member)
            print(results)
            print(results[0]['brand'])
            #print(results['brand'])  #Introduce Error
            logging.debug("User logged in")
            newrelic.agent.add_custom_parameter('car_brand', results[0]['brand'])
            newrelic.agent.add_custom_parameter('car_model', results[0]['model'])
            newrelic.agent.add_custom_parameter('car_range', results[0]['range'])
            newrelic.agent.add_custom_parameter('car_user', session['user'])
            newrelic.agent.record_custom_event('car_event_type', {'car_brand2' : results[0]['brand'], 'car_model2' :results[0]['model'], 'car_range2' : results[0]['range'], 'car_user2' : session['user']})
            return jsonify(results)

app.run()
