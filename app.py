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
    {"id": 1, "category": "hul", "author": "Thomas Nielsen", "description": "Mange huller på vejen", "date": "11-04-2024", "long": 10.158090, "lat": 56.195924},
    {"id": 2, "category": "vej", "author": "Mette Pedersen", "description": "Revner i asfalten forårsager fare", "date": "22-05-2023", "long": 10.160080, "lat": 56.187509},
    {"id": 3, "category": "trafik", "author": "Lars Hansen", "description": "Trafiklys fungerer ikke korrekt", "date": "14-09-2023", "long": 10.165892, "lat": 56.182765},
    {"id": 4, "category": "fortov", "author": "Maria Larsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "03-12-2022", "long": 10.168093, "lat": 56.175302},
    {"id": 5, "category": "hul", "author": "Anders Sørensen", "description": "Mange huller på vejen", "date": "25-08-2022", "long": 10.173490, "lat": 56.169102},
    {"id": 6, "category": "park", "author": "Lise Mikkelsen", "description": "Overgroet vegetation i parken", "date": "17-02-2023", "long": 10.181271, "lat": 56.163491},
    {"id": 7, "category": "lys", "author": "Henrik Jensen", "description": "Gadebelysning flimrer om natten", "date": "09-06-2022", "long": 10.187830, "lat": 56.158901},
    {"id": 8, "category": "vej", "author": "Anne Christensen", "description": "Revner i asfalten forårsager fare", "date": "28-11-2023", "long": 10.193528, "lat": 56.154260},
    {"id": 9, "category": "trafik", "author": "Søren Larsen", "description": "Trafiklys fungerer ikke korrekt", "date": "19-05-2022", "long": 10.201013, "lat": 56.150615},
    {"id": 10, "category": "fortov", "author": "Maria Andersen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "02-09-2023", "long": 10.207211, "lat": 56.146970},
    {"id": 11, "category": "hul", "author": "Anders Petersen", "description": "Mange huller på vejen", "date": "13-01-2024", "long": 10.214015, "lat": 56.142904},
    {"id": 12, "category": "park", "author": "Lene Nielsen", "description": "Overgroet vegetation i parken", "date": "06-04-2023", "long": 10.220419, "lat": 56.139441},
    {"id": 13, "category": "lys", "author": "Morten Madsen", "description": "Gadebelysning flimrer om natten", "date": "25-10-2023", "long": 10.227311, "lat": 56.135587},
    {"id": 14, "category": "vej", "author": "Maria Christensen", "description": "Revner i asfalten forårsager fare", "date": "17-03-2022", "long": 10.234676, "lat": 56.131738},
    {"id": 15, "category": "trafik", "author": "Anders Jørgensen", "description": "Trafiklys fungerer ikke korrekt", "date": "08-08-2022", "long": 10.242499, "lat": 56.127805},
    {"id": 16, "category": "fortov", "author": "Mette Sørensen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "29-12-2022", "long": 10.250761, "lat": 56.123804},
    {"id": 17, "category": "hul", "author": "Lars Jensen", "description": "Mange huller på vejen", "date": "20-06-2023", "long": 10.259442, "lat": 56.119752},
    {"id": 18, "category": "park", "author": "Henrik Pedersen", "description": "Overgroet vegetation i parken", "date": "11-09-2023", "long": 10.268511, "lat": 56.115665},
    {"id": 19, "category": "lys", "author": "Maria Hansen", "description": "Gadebelysning flimrer om natten", "date": "03-02-2024", "long": 10.277929, "lat": 56.111548},
    {"id": 20, "category": "vej", "author": "Lars Andersen", "description": "Revner i asfalten forårsager fare", "date": "25-07-2022", "long": 10.287654, "lat": 56.107411},
    {"id": 21, "category": "trafik", "author": "Mette Jensen", "description": "Trafiklys fungerer ikke korrekt", "date": "16-11-2022", "long": 10.297634, "lat": 56.103264},
    {"id": 22, "category": "fortov", "author": "Anders Madsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "08-04-2023", "long": 10.307821, "lat": 56.099114},
    {"id": 23, "category": "hul", "author": "Lene Pedersen", "description": "Mange huller på vejen", "date": "29-08-2022", "long": 10.318185, "lat": 56.094968},
    {"id": 24, "category": "park", "author": "Peter Sørensen", "description": "Overgroet vegetation i parken", "date": "21-12-2023", "long": 10.328692, "lat": 56.090834},
    {"id": 25, "category": "lys", "author": "Lene Madsen", "description": "Gadebelysning flimrer om natten", "date": "13-05-2023", "long": 10.339312, "lat": 56.086717},
    {"id": 26, "category": "vej", "author": "Mette Nielsen", "description": "Revner i asfalten forårsager fare", "date": "05-10-2022", "long": 10.350017, "lat": 56.082622},
    {"id": 27, "category": "trafik", "author": "Henrik Pedersen", "description": "Trafiklys fungerer ikke korrekt", "date": "26-01-2024", "long": 10.360778, "lat": 56.078554},
    {"id": 28, "category": "fortov", "author": "Morten Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "18-06-2023", "long": 10.371566, "lat": 56.074518},
    {"id": 29, "category": "hul", "author": "Lise Sørensen", "description": "Mange huller på vejen", "date": "10-10-2023", "long": 10.382355, "lat": 56.070517},
    {"id": 30, "category": "park", "author": "Morten Jensen", "description": "Overgroet vegetation i parken", "date": "02-03-2022", "long": 10.393118, "lat": 56.066554},
    {"id": 31, "category": "lys", "author": "Mette Pedersen", "description": "Gadebelysning flimrer om natten", "date": "23-07-2022", "long": 10.403830, "lat": 56.062632},
    {"id": 32, "category": "vej", "author": "Henrik Madsen", "description": "Revner i asfalten forårsager fare", "date": "15-12-2022", "long": 10.414465, "lat": 56.058753},
    {"id": 33, "category": "trafik", "author": "Lene Hansen", "description": "Trafiklys fungerer ikke korrekt", "date": "08-04-2023", "long": 10.425002, "lat": 56.054920},
    {"id": 34, "category": "fortov", "author": "Peter Jensen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "31-08-2022", "long": 10.435418, "lat": 56.051137},
    {"id": 35, "category": "hul", "author": "Henrik Sørensen", "description": "Mange huller på vejen", "date": "22-01-2024", "long": 10.445684, "lat": 56.047410},
    {"id": 36, "category": "park", "author": "Mette Andersen", "description": "Overgroet vegetation i parken", "date": "15-05-2023", "long": 10.455769, "lat": 56.043742},
    {"id": 37, "category": "lys", "author": "Lars Madsen", "description": "Gadebelysning flimrer om natten", "date": "08-09-2023", "long": 10.465628, "lat": 56.040135},
    {"id": 38, "category": "vej", "author": "Anne Christensen", "description": "Revner i asfalten forårsager fare", "date": "01-01-2024", "long": 10.475206, "lat": 56.036589},
    {"id": 39, "category": "trafik", "author": "Lene Nielsen", "description": "Trafiklys fungerer ikke korrekt", "date": "25-04-2022", "long": 10.484457, "lat": 56.033105},
    {"id": 40, "category": "fortov", "author": "Peter Hansen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "17-09-2023", "long": 10.493332, "lat": 56.029684},
    {"id": 41, "category": "hul", "author": "Mette Pedersen", "description": "Mange huller på vejen", "date": "10-01-2023", "long": 10.501783, "lat": 56.026327},
    {"id": 42, "category": "park", "author": "Henrik Jensen", "description": "Overgroet vegetation i parken", "date": "05-06-2022", "long": 10.509758, "lat": 56.023033},
    {"id": 43, "category": "lys", "author": "Lars Andersen", "description": "Gadebelysning flimrer om natten", "date": "29-10-2022", "long": 10.517214, "lat": 56.019803},
    {"id": 44, "category": "vej", "author": "Anne Madsen", "description": "Revner i asfalten forårsager fare", "date": "22-03-2023", "long": 10.524109, "lat": 56.016636},
    {"id": 45, "category": "trafik", "author": "Henrik Sørensen", "description": "Trafiklys fungerer ikke korrekt", "date": "16-08-2022", "long": 10.530413, "lat": 56.013534},
    {"id": 46, "category": "fortov", "author": "Mette Hansen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "09-01-2023", "long": 10.536101, "lat": 56.010495},
    {"id": 47, "category": "hul", "author": "Lars Pedersen", "description": "Mange huller på vejen", "date": "04-05-2024", "long": 10.541150, "lat": 56.007520},
    {"id": 48, "category": "park", "author": "Mette Nielsen", "description": "Overgroet vegetation i parken", "date": "29-09-2022", "long": 10.545545, "lat": 56.004609},
    {"id": 49, "category": "lys", "author": "Peter Larsen", "description": "Gadebelysning flimrer om natten", "date": "24-01-2023", "long": 10.549273, "lat": 56.001762},
    {"id": 50, "category": "vej", "author": "Lise Andersen", "description": "Revner i asfalten forårsager fare", "date": "19-06-2022", "long": 10.552326, "lat": 55.998979},
    {"id": 51, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "15-11-2023", "long": 10.554702, "lat": 55.996259},
    {"id": 52, "category": "fortov", "author": "Mette Sørensen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "12-04-2023", "long": 10.556403, "lat": 55.993603},
    {"id": 53, "category": "hul", "author": "Lars Nielsen", "description": "Mange huller på vejen", "date": "10-09-2023", "long": 10.557435, "lat": 55.991010},
    {"id": 54, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "09-02-2024", "long": 10.557805, "lat": 55.988480},
    {"id": 55, "category": "lys", "author": "Peter Hansen", "description": "Gadebelysning flimrer om natten", "date": "10-07-2022", "long": 10.557520, "lat": 55.986014},
    {"id": 56, "category": "vej", "author": "Lise Larsen", "description": "Revner i asfalten forårsager fare", "date": "12-12-2022", "long": 10.556588, "lat": 55.983610},
    {"id": 57, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "15-05-2023", "long": 10.555020, "lat": 55.981270},
    {"id": 58, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "19-10-2023", "long": 10.552825, "lat": 55.978992},
    {"id": 59, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "24-03-2022", "long": 10.550010, "lat": 55.976776},
    {"id": 60, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "28-08-2023", "long": 10.546585, "lat": 55.974623},
    {"id": 61, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "03-01-2024", "long": 10.542558, "lat": 55.972533},
    {"id": 62, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "08-06-2022", "long": 10.538146, "lat": 55.970506},
    {"id": 63, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "14-11-2022", "long": 10.533370, "lat": 55.968541},
    {"id": 64, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "20-04-2023", "long": 10.528250, "lat": 55.966638},
    {"id": 65, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "26-09-2023", "long": 10.522808, "lat": 55.964798},
    {"id": 66, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "03-02-2022", "long": 10.517057, "lat": 55.963020},
    {"id": 67, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "10-07-2022", "long": 10.510999, "lat": 55.961305},
    {"id": 68, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "17-12-2022", "long": 10.504647, "lat": 55.959653},
    {"id": 69, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "25-05-2023", "long": 10.497996, "lat": 55.958064},
    {"id": 70, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "03-11-2022", "long": 10.491055, "lat": 55.956538},
    {"id": 71, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "12-04-2024", "long": 10.483835, "lat": 55.955075},
    {"id": 72, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "22-09-2022", "long": 10.476349, "lat": 55.953675},
    {"id": 73, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "03-02-2023", "long": 10.468610, "lat": 55.952338},
    {"id": 74, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "14-07-2022", "long": 10.460634, "lat": 55.951064},
    {"id": 75, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "25-12-2022", "long": 10.452437, "lat": 55.949852},
    {"id": 76, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "05-06-2023", "long": 10.444039, "lat": 55.948703},
    {"id": 77, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "16-11-2023", "long": 10.435459, "lat": 55.947616},
    {"id": 78, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "27-04-2024", "long": 10.426716, "lat": 55.946592},
    {"id": 79, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "08-09-2022", "long": 10.417831, "lat": 55.945631},
    {"id": 80, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "19-02-2023", "long": 10.408825, "lat": 55.944733},
    {"id": 81, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "02-07-2022", "long": 10.399718, "lat": 55.943898},
    {"id": 82, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "14-12-2023", "long": 10.390529, "lat": 55.943125},
    {"id": 83, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "26-05-2023", "long": 10.381281, "lat": 55.942414},
    {"id": 84, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "08-10-2022", "long": 10.372000, "lat": 55.941766},
    {"id": 85, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "21-03-2023", "long": 10.362714, "lat": 55.941180},
    {"id": 86, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "03-08-2022", "long": 10.353456, "lat": 55.940655},
    {"id": 87, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "16-01-2024", "long": 10.344262, "lat": 55.940193},
    {"id": 88, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "30-06-2023", "long": 10.335170, "lat": 55.939792},
    {"id": 89, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "14-11-2023", "long": 10.326212, "lat": 55.939452},
    {"id": 90, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "27-04-2022", "long": 10.317428, "lat": 55.939174},
    {"id": 91, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "10-09-2023", "long": 10.308868, "lat": 55.938958},
    {"id": 92, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "22-02-2023", "long": 10.300578, "lat": 55.938804},
    {"id": 93, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "06-07-2022", "long": 10.292600, "lat": 55.938712},
    {"id": 94, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "18-12-2023", "long": 10.284973, "lat": 55.938682},
    {"id": 95, "category": "hul", "author": "Lars Sørensen", "description": "Mange huller på vejen", "date": "02-06-2023", "long": 10.277732, "lat": 55.938714},
    {"id": 96, "category": "park", "author": "Anne Pedersen", "description": "Overgroet vegetation i parken", "date": "15-11-2022", "long": 10.270912, "lat": 55.938808},
    {"id": 97, "category": "lys", "author": "Peter Nielsen", "description": "Gadebelysning flimrer om natten", "date": "29-04-2023", "long": 10.264546, "lat": 55.938964},
    {"id": 98, "category": "vej", "author": "Lise Hansen", "description": "Revner i asfalten forårsager fare", "date": "12-09-2022", "long": 10.258665, "lat": 55.939182},
    {"id": 99, "category": "trafik", "author": "Henrik Madsen", "description": "Trafiklys fungerer ikke korrekt", "date": "25-02-2023", "long": 10.253292, "lat": 55.939461},
    {"id": 100, "category": "fortov", "author": "Mette Nielsen", "description": "Beskadiget fortov udgør risiko for at snuble", "date": "09-07-2023", "long": 10.248449, "lat": 55.939802}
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
@app.route("/tips", methods=["GET"])
def get_tips():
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
    longtitude = request_data["lng"]
    latitude = request_data["lat"]
    if len(tip_list) < 1:
        new_id = 0
    else:
        new_id = tip_list[-1]["id"] + 1
    
    tip_list.append({"id": new_id, "category": category, "author":author, "description": description, "date":currentDate, "long":longtitude, "lat":latitude})
    print({"id": new_id, "category": category, "author":author, "description": description, "date":currentDate, "long":longtitude, "lat":latitude})
    return make_response(jsonify({"id": new_id, "category": category, "author":author, "description": description, "date":currentDate, "long":longtitude, "lat":latitude}), 200)

"""
Delete todo handler deletes the todo with a specific id (/todo/:id)
The client code imples a contract:
calling the server with DELETE on /todo should remove the todo with the provided id.
"""
@app.route("/todo/<path:id>", methods=["DELETE"])
def delete_tip(id):
   print(id)
   for i in range(len(tip_list)):
       if str(tip_list[i]['id']) == id:
           print("deleting  tip")
           del tip_list[i]
           break
   print(tip_list)
   return make_response("200")

@app.route("/<path:path>")
def send_static_files(path):
    return send_from_directory(staticDir, path)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=8080, debug=True)



