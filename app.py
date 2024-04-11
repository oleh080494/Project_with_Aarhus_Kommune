from pathlib import Path

from flask import Flask
from flask import send_from_directory
from flask import render_template
from flask import request
from flask import make_response, jsonify

from datetime import date
import random,time


clientDir = Path('client/')
staticDir = Path('client/public/')

tip_list = [
    {"id": 1, "category": "hole", "author":"thomas", "description": "tons of holes", "date":"11-04-2024", "long":51.32232, "lat":43.1321}
]

app = Flask(__name__, template_folder=clientDir)

"""
Handler returns the todo.html page to the client
"""
@app.route("/")
def todo_application():
    return render_template('todo.html')

"""
Todo handler should return all the todos in todoList as JSON

The client code imples a contract:
calling the server with GET on /todo should return all todos
"""
@app.route("/todo", methods=["GET"])
def get_todo():
    return make_response(jsonify(tip_list), "200")

"""
Post todo handler adds a todo to the list

The client code imples a contract:
calling the server with POST on /todo should add the incoming todo to our todoList and return the object with an id
{id: <id>, todo: <todotext>}
"""
@app.route("/tip", methods=["GET","POST"])
def post_tip():
    request_data = request.get_json()
    description = request_data["description"]
    category = request_data["category"]
    author = request_data["author"]
    currentDate = date.today()
    longtitude = request_data["long"]
    latitude = request_data["lat"]
    if len(tip_list) < 1:
        new_id = 0
    else:
        new_id = tip_list[-1]["id"] + 1
    
    tip_list.append({"id": new_id, "category": category, "author":author, "description": description, "date":currentDate, "long":longtitude, "lat":latitude})
    print("id: " + str(new_id))
    print(tip_list)
    return make_response(jsonify({"id": new_id, "category": category, "author":author, "description": description, "date":currentDate, "long":longtitude, "lat":latitude}), 200)

"""
Delete todo handler deletes the todo with a specific id (/todo/:id)
The client code imples a contract:
calling the server with DELETE on /todo should remove the todo with the provided id.
"""
@app.route("/todo/<path:id>", methods=["DELETE"])
def delete_todo(id):
   print(id)
   for i in range(len(tip_list)):
       if str(tip_list[i]['id']) == id:
           print("deleting  todo")
           del tip_list[i]
           break
   print(tip_list)
   return make_response("200")

@app.route("/<path:path>")
def send_static_files(path):
    return send_from_directory(staticDir, path)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=8080, debug=True)




# Function to generate random date within the last 3 years
def random_date():
    return time.strftime("%d-%m-%Y", time.localtime(random.randint(time.time() - 94608000, time.time())))

# Function to generate a random Danish name
def random_danish_name():
    first_names = ["Lars", "Hans", "Niels", "Mette", "Pernille", "Søren", "Jørgen", "Karen", "Else", "Peter"]
    last_names = ["Nielsen", "Hansen", "Jensen", "Madsen", "Pedersen", "Olsen", "Christensen", "Andersen"]
    return random.choice(first_names) + " " + random.choice(last_names)

# Generate list of 100 dictionaries

for i in range(100):
    category = random.choice(["hole", "road", "traffic", "park", "light", "sidewalk"])
    description = ""
    if category == "hole":
        description = "Numerous potholes on the road"
    elif category == "road":
        description = "Cracks on the pavement causing hazard"
    elif category == "traffic":
        description = "Traffic lights not functioning properly"
    elif category == "park":
        description = "Overgrown vegetation in the park"
    elif category == "light":
        description = "Street lights flickering at night"
    elif category == "sidewalk":
        description = "Damaged sidewalk posing tripping risk"

    tip_list.append({
        "id": i+1,
        "category": category,
        "author": random_danish_name(),
        "description": description,
        "date": random_date(),
        "long": random.uniform(10.15, 10.25),  # Longitude around Aarhus, Denmark
        "lat": random.uniform(56.13, 56.17)    # Latitude around Aarhus, Denmark
    })

# Print the list
for entry in data:
    print(entry)