from pathlib import Path

from flask import Flask
from flask import send_from_directory
from flask import render_template
from flask import request
from flask import make_response, jsonify


clientDir = Path('client/')
staticDir = Path('client/public/')

todoList = [
    {"id": 0, "todo":"Add client code to your example"},
    {"id": 1,"todo":"Make sure the CSS and JavaScript is in the correct folder"},
    {"id": 2, "todo":"Run your server to verify the static files"},
    {"id": 3, "todo":"Implement the GET todoHandler"},
    {"id": 4, "todo":"Implement the POST todoHandler"},
    {"id": 5, "todo":"Implement the DELETE todoHandler"}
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
    return make_response(jsonify(todoList), "200")

"""
Post todo handler adds a todo to the list

The client code imples a contract:
calling the server with POST on /todo should add the incoming todo to our todoList and return the object with an id
{id: <id>, todo: <todotext>}
"""
@app.route("/todo", methods=["POST"])
def post_todo():

    request_data = request.get_json()
    text = request_data["todo"]
    if len(todoList) < 1:
        new_id = 0
    else:
        new_id = todoList[-1]["id"] + 1
    
    todoList.append({"id": new_id, "todo": text})
    print("id: " + str(new_id))
    print(todoList)
    return make_response(jsonify({"id": new_id, "todo": text}), 200)

"""
Delete todo handler deletes the todo with a specific id (/todo/:id)
The client code imples a contract:
calling the server with DELETE on /todo should remove the todo with the provided id.
"""
@app.route("/todo/<path:id>", methods=["DELETE"])
def delete_todo(id):
   print(id)
   for i in range(len(todoList)):
       if str(todoList[i]['id']) == id:
           print("deleting  todo")
           del todoList[i]
           break
   print(todoList)
   return make_response("200")

@app.route("/<path:path>")
def send_static_files(path):
    return send_from_directory(staticDir, path)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=8080, debug=True)