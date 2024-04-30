from pathlib import Path

from flask import Flask
from flask import send_from_directory
from flask import render_template
from flask import request
from flask import make_response, jsonify
from datetime import datetime
import json

import geopy.distance

from datetime import date
import random
import time


clientDir = Path('client/')
staticDir = Path('client/public/')

tip_list = [
    {"id": 1, "status": "godkendt", "category": "road", "author": "Hans Jensen", "description": "Cracks on the pavement causing hazard",
        "date": "2024-09-01", "long": 10.22408646916821, "lat": 56.14284436612365},
    {"id": 2, "status": "godkendt", "category": "hole", "author": "Mette Olsen", "description": "Numerous potholes on the road",
        "date": "2023-02-15", "long": 10.167064242013194, "lat": 56.14618910192493},
    {"id": 3, "status": "godkendt", "category": "light", "author": "Peter Jensen",
        "description": "Street lights flickering at night", "date": "2022-03-07", "long": 10.246482679025124, "lat": 56.15530379890539},
    {"id": 4, "status": "godkendt", "category": "hole", "author": "Else Hansen", "description": "Numerous potholes on the road",
        "date": "2022-09-16", "long": 10.216819448854248, "lat": 56.139840022080074},
    {"id": 5, "status": "godkendt", "category": "traffic", "author": "Karen Christensen",
        "description": "Traffic lights not functioning properly", "date": "2023-06-02", "long": 10.161700090458604, "lat": 56.134848218715104},
    {"id": 6, "status": "godkendt", "category": "sidewalk", "author": "Hans Madsen",
        "description": "Damaged sidewalk posing tripping risk", "date": "2023-08-11", "long": 10.233863862858453, "lat": 56.16758989132082},
    {"id": 7, "status": "godkendt", "category": "park", "author": "Pernille Nielsen",
        "description": "Overgrown vegetation in the park", "date": "2023-06-19", "long": 10.167207669243738, "lat": 56.13548890543957},
    {"id": 8, "status": "godkendt", "category": "light", "author": "Karen Jensen",
        "description": "Street lights flickering at night", "date": "2022-11-17", "long": 10.182689071058497, "lat": 56.14360111342151},
    {"id": 9, "status": "godkendt", "category": "road", "author": "Pernille Nielsen",
        "description": "Cracks on the pavement causing hazard", "date": "2022-10-10", "long": 10.155722169827847, "lat": 56.14769235298683},
    {"id": 10, "status": "godkendt",  "category": "traffic", "author": "Niels Jensen",
        "description": "Traffic lights not functioning properly", "date": "2022-01-18", "long": 10.223556907309916, "lat": 56.15384657460169},
    {"id": 11, "status": "godkendt",  "category": "hole", "author": "Hans Nielsen",
        "description": "Numerous potholes on the road", "date": "2022-05-18", "long": 10.18645082821683, "lat": 56.164125773344875},
    {"id": 12, "status": "godkendt",  "category": "park", "author": "Jørgen Pedersen",
        "description": "Overgrown vegetation in the park", "date": "2024-02-04", "long": 10.183363829265363, "lat": 56.16167293528593},
    {"id": 13, "status": "godkendt",  "category": "light", "author": "Peter Christensen",
        "description": "Street lights flickering at night", "date": "2022-06-28", "long": 10.21365417545912, "lat": 56.15274495632079},
    {"id": 14, "status": "godkendt",  "category": "road", "author": "Hans Madsen",
        "description": "Cracks on the pavement causing hazard", "date": "2022-06-22", "long": 10.207202080188877, "lat": 56.1535031609728},
    {"id": 15, "status": "godkendt",  "category": "hole", "author": "Else Christensen",
        "description": "Numerous potholes on the road", "date": "2023-04-24", "long": 10.223690747221052, "lat": 56.149293002779665},
    {"id": 16, "status": "godkendt",  "category": "traffic", "author": "Hans Olsen",
        "description": "Traffic lights not functioning properly", "date": "2023-10-11", "long": 10.217312543361685, "lat": 56.14862268434428},
    {"id": 17, "status": "godkendt",  "category": "sidewalk", "author": "Pernille Jensen",
        "description": "Damaged sidewalk posing tripping risk", "date": "2022-11-05", "long": 10.227295833449294, "lat": 56.15635846712843},
    {"id": 18, "status": "godkendt",  "category": "park", "author": "Else Jensen",
        "description": "Overgrown vegetation in the park", "date": "2023-08-12", "long": 10.233535319860876, "lat": 56.16611545575656},
    {"id": 19, "status": "godkendt",  "category": "light", "author": "Lars Madsen",
        "description": "Street lights flickering at night", "date": "2022-09-11", "long": 10.18417522578784, "lat": 56.154491728692196},
    {"id": 20, "status": "godkendt",  "category": "road", "author": "Else Nielsen",
        "description": "Cracks on the pavement causing hazard", "date": "2024-04-12", "long": 10.224159120717793, "lat": 56.16572878763494},
    {"id": 21, "status": "godkendt",  "category": "hole", "author": "Pernille Nielsen",
        "description": "Numerous potholes on the road", "date": "2024-01-11", "long": 10.21668715624333, "lat": 56.142668296648036},
    {"id": 22, "status": "godkendt",  "category": "park", "author": "Jørgen Hansen",
        "description": "Overgrown vegetation in the park", "date": "2023-06-20", "long": 10.232370862101644, "lat": 56.147857137018446},
    {"id": 23, "status": "godkendt",  "category": "light", "author": "Niels Jensen",
        "description": "Street lights flickering at night", "date": "2024-04-23", "long": 10.244451791183778, "lat": 56.16317921564044},
    {"id": 24, "status": "godkendt",  "category": "road", "author": "Karen Jensen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-07-23", "long": 10.206000249791195, "lat": 56.15488018053959},
    {"id": 25, "status": "uplanlagt",  "category": "traffic", "author": "Lars Hansen",
        "description": "Traffic lights not functioning properly", "date": "2023-09-19", "long": 10.190446648951463, "lat": 56.158623142104784},
    {"id": 26, "status": "uplanlagt",  "category": "sidewalk", "author": "Niels Madsen",
        "description": "Damaged sidewalk posing tripping risk", "date": "2024-12-03", "long": 10.157140586137524, "lat": 56.163108190310775},
    {"id": 27, "status": "uplanlagt",  "category": "hole", "author": "Jørgen Olsen",
        "description": "Numerous potholes on the road", "date": "2022-09-12", "long": 10.229582494458416, "lat": 56.13815622478691},
    {"id": 28, "status": "uplanlagt",  "category": "park", "author": "Mette Madsen",
        "description": "Overgrown vegetation in the park", "date": "2023-08-20", "long": 10.2013146802631, "lat": 56.15518806395329},
    {"id": 29, "status": "uplanlagt",  "category": "light", "author": "Hans Nielsen",
        "description": "Street lights flickering at night", "date": "2022-03-25", "long": 10.239624258574163, "lat": 56.140530635510595},
    {"id": 30, "status": "uplanlagt",  "category": "road", "author": "Else Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-01-20", "long": 10.183731654621202, "lat": 56.16071689062872},
    {"id": 31, "status": "uplanlagt",  "category": "hole", "author": "Jørgen Jensen",
        "description": "Numerous potholes on the road", "date": "2023-09-12", "long": 10.177063301492675, "lat": 56.14502207518125},
    {"id": 32, "status": "uplanlagt",  "category": "traffic", "author": "Karen Nielsen",
        "description": "Traffic lights not functioning properly", "date": "2022-09-22", "long": 10.182869499165943, "lat": 56.15123338431891},
    {"id": 33, "status": "uplanlagt",  "category": "sidewalk", "author": "Niels Hansen",
        "description": "Damaged sidewalk posing tripping risk", "date": "2023-03-19", "long": 10.202240947191547, "lat": 56.15426286230858},
    {"id": 34, "status": "uplanlagt",  "category": "park", "author": "Lars Pedersen",
        "description": "Overgrown vegetation in the park", "date": "2023-01-20", "long": 10.204727020081413, "lat": 56.149500702936204},
    {"id": 35, "status": "uplanlagt",  "category": "light", "author": "Else Madsen",
        "description": "Street lights flickering at night", "date": "2023-03-12", "long": 10.174745303689664, "lat": 56.16101511272968},
    {"id": 36, "status": "uplanlagt",  "category": "road", "author": "Jørgen Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2022-11-28", "long": 10.19472554074842, "lat": 56.15854216053689},
    {"id": 37, "status": "uplanlagt",  "category": "hole", "author": "Else Madsen",
        "description": "Numerous potholes on the road", "date": "2023-10-08", "long": 10.243013389689774, "lat": 56.16569718563099},
    {"id": 38, "status": "uplanlagt",  "category": "park", "author": "Hans Jensen",
        "description": "Overgrown vegetation in the park", "date": "2023-10-15", "long": 10.207665024778468, "lat": 56.14822615619695},
    {"id": 39, "status": "uplanlagt",  "category": "light", "author": "Mette Nielsen",
        "description": "Street lights flickering at night", "date": "2024-01-10", "long": 10.207925407059045, "lat": 56.14944871551053},
    {"id": 40, "status": "uplanlagt",  "category": "road", "author": "Niels Olsen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-03-12", "long": 10.21070981814534, "lat": 56.143451932266534},
    {"id": 41, "status": "uplanlagt",  "category": "hole", "author": "Karen Christensen",
        "description": "Numerous potholes on the road", "date": "2023-03-05", "long": 10.213978524276467, "lat": 56.14983554982827},
    {"id": 42, "status": "uplanlagt",  "category": "park", "author": "Lars Hansen",
        "description": "Overgrown vegetation in the park", "date": "2023-03-14", "long": 10.166805445436507, "lat": 56.15329674898875},
    {"id": 43, "status": "uplanlagt",  "category": "light", "author": "Hans Madsen",
        "description": "Street lights flickering at night", "date": "2022-11-29", "long": 10.182345007947363, "lat": 56.151526342238065},
    {"id": 44, "status": "uplanlagt",  "category": "road", "author": "Mette Madsen",
        "description": "Cracks on the pavement causing hazard", "date": "2022-11-20", "long": 10.219882268089406, "lat": 56.14561260017315},
    {"id": 45, "status": "uplanlagt",  "category": "hole", "author": "Karen Christensen",
        "description": "Numerous potholes on the road", "date": "2023-05-02", "long": 10.206978429785828, "lat": 56.15435095072653},
    {"id": 46, "status": "uplanlagt",  "category": "park", "author": "Hans Christensen",
        "description": "Overgrown vegetation in the park", "date": "2023-10-13", "long": 10.236414772348326, "lat": 56.14464526300905},
    {"id": 47, "status": "uplanlagt",  "category": "light", "author": "Niels Christensen",
        "description": "Street lights flickering at night", "date": "2022-06-25", "long": 10.178858696209085, "lat": 56.15589644857632},
    {"id": 48, "status": "uplanlagt",  "category": "road", "author": "Else Madsen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-04-15", "long": 10.197389928176712, "lat": 56.15510017124011},
    {"id": 49, "status": "uplanlagt",  "category": "hole", "author": "Karen Olsen",
        "description": "Numerous potholes on the road", "date": "2023-06-20", "long": 10.219139365723616, "lat": 56.14089816135615},
    {"id": 50, "status": "uplanlagt",  "category": "park", "author": "Jørgen Jensen",
        "description": "Overgrown vegetation in the park", "date": "2023-08-20", "long": 10.198064862282618, "lat": 56.15072711165545},
    {"id": 51, "status": "uplanlagt", "category": "light", "author": "Else Christensen",
        "description": "Street lights flickering at night", "date": "2023-06-10", "long": 10.197207144398195, "lat": 56.14874763762364},
    {"id": 52, "status": "uplanlagt", "category": "road", "author": "Lars Madsen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-12-27", "long": 10.24040018353587, "lat": 56.14664704032413},
    {"id": 53, "status": "uplanlagt", "category": "hole", "author": "Karen Madsen",
        "description": "Numerous potholes on the road", "date": "2022-11-17", "long": 10.238971863963285, "lat": 56.1493662229745},
    {"id": 54, "status": "uplanlagt", "category": "park", "author": "Lars Christensen",
        "description": "Overgrown vegetation in the park", "date": "2024-01-27", "long": 10.229119344841108, "lat": 56.16451248492984},
    {"id": 55, "status": "uplanlagt", "category": "light", "author": "Jørgen Jensen",
        "description": "Street lights flickering at night", "date": "2022-09-23", "long": 10.229573947541535, "lat": 56.14677427675692},
    {"id": 56, "status": "uplanlagt", "category": "road", "author": "Else Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-07-18", "long": 10.207501152468105, "lat": 56.14467465267605},
    {"id": 57, "status": "uplanlagt", "category": "hole", "author": "Niels Jensen",
        "description": "Numerous potholes on the road", "date": "2022-08-09", "long": 10.168558433119528, "lat": 56.15306354437841},
    {"id": 58, "status": "uplanlagt", "category": "park", "author": "Hans Nielsen",
        "description": "Overgrown vegetation in the park", "date": "2022-08-09", "long": 10.185000089166243, "lat": 56.15585611005884},
    {"id": 59, "status": "uplanlagt", "category": "light", "author": "Karen Jensen",
        "description": "Street lights flickering at night", "date": "2023-05-02", "long": 10.165513547106322, "lat": 56.160206690886234},
    {"id": 60, "status": "uplanlagt", "category": "road", "author": "Lars Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2024-04-03", "long": 10.243611776025586, "lat": 56.141029668590525},
    {"id": 61, "status": "uplanlagt", "category": "hole", "author": "Else Christensen",
        "description": "Numerous potholes on the road", "date": "2022-11-10", "long": 10.21026274539205, "lat": 56.1527155418841},
    {"id": 62, "status": "startet", "category": "park", "author": "Jørgen Nielsen",
        "description": "Overgrown vegetation in the park", "date": "2023-11-24", "long": 10.236929695740603, "lat": 56.15596750718677},
    {"id": 63, "status": "startet", "category": "light", "author": "Karen Olsen",
        "description": "Street lights flickering at night", "date": "2023-02-14", "long": 10.19358957838646, "lat": 56.14947607635208},
    {"id": 64, "status": "startet", "category": "road", "author": "Hans Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-01-05", "long": 10.209199229542918, "lat": 56.14970129121524},
    {"id": 65, "status": "startet", "category": "hole", "author": "Mette Jensen",
        "description": "Numerous potholes on the road", "date": "2023-09-23", "long": 10.22667118308123, "lat": 56.14551668966042},
    {"id": 66, "status": "startet", "category": "park", "author": "Else Nielsen",
        "description": "Overgrown vegetation in the park", "date": "2023-07-30", "long": 10.20808750097518, "lat": 56.14521874319489},
    {"id": 67, "status": "startet", "category": "light", "author": "Karen Christensen",
        "description": "Street lights flickering at night", "date": "2023-05-01", "long": 10.206713232625457, "lat": 56.1473609390652},
    {"id": 68, "status": "startet", "category": "road", "author": "Hans Olsen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-02-10", "long": 10.23327731907611, "lat": 56.14519565555896},
    {"id": 69, "status": "startet", "category": "hole", "author": "Pernille Christensen",
        "description": "Numerous potholes on the road", "date": "2023-01-29", "long": 10.192566541867784, "lat": 56.1486245365182},
    {"id": 70, "status": "startet", "category": "park", "author": "Jørgen Madsen",
        "description": "Overgrown vegetation in the park", "date": "2023-01-29", "long": 10.203815863249135, "lat": 56.14504453997796},
    {"id": 71, "status": "startet", "category": "light", "author": "Else Christensen",
        "description": "Street lights flickering at night", "date": "2023-02-07", "long": 10.206868726609578, "lat": 56.152884032827444},
    {"id": 72, "status": "startet", "category": "road", "author": "Karen Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2024-02-11", "long": 10.177625298279036, "lat": 56.14860123866798},
    {"id": 73, "status": "startet", "category": "hole", "author": "Hans Olsen", "description": "Numerous potholes on the road",
        "date": "2022-05-29", "long": 10.187379493493827, "lat": 56.14832410552259},
    {"id": 74, "status": "startet", "category": "park", "author": "Mette Christensen",
        "description": "Overgrown vegetation in the park", "date": "2022-07-19", "long": 10.206690369448882, "lat": 56.147074860147615},
    {"id": 75, "status": "startet", "category": "light", "author": "Hans Madsen", "description": "Street lights flickering at night",
        "date": "2023-05-11", "long": 10.235792869738824, "lat": 56.14590210615662},
    {"id": 76, "status": "startet", "category": "road", "author": "Lars Nielsen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-07-10", "long": 10.196833600861568, "lat": 56.15640437577741},
    {"id": 77, "status": "startet", "category": "hole", "author": "Hans Madsen", "description": "Numerous potholes on the road",
        "date": "2024-03-04", "long": 10.226485332192487, "lat": 56.1520243482274},
    {"id": 78, "status": "startet", "category": "park", "author": "Else Nielsen",
        "description": "Overgrown vegetation in the park", "date": "2022-08-28", "long": 10.217746857496163, "lat": 56.1442752135883},
    {"id": 79, "status": "startet", "category": "light", "author": "Karen Christensen",
        "description": "Street lights flickering at night", "date": "2024-02-24", "long": 10.203121970774068, "lat": 56.15100469016833},
    {"id": 80, "status": "startet", "category": "road", "author": "Niels Jensen", "description": "Cracks on the pavement causing hazard",
        "date": "2023-09-08", "long": 10.204722922598523, "lat": 56.14206291253398},
    {"id": 81, "status": "startet", "category": "hole", "author": "Jørgen Madsen",
        "description": "Numerous potholes on the road", "date": "2023-11-16", "long": 10.183104465786894, "lat": 56.15498902805234},
    {"id": 82, "status": "startet", "category": "park", "author": "Hans Christensen",
        "description": "Overgrown vegetation in the park", "date": "2023-04-30", "long": 10.217632731517372, "lat": 56.14802824078542},
    {"id": 83, "status": "startet", "category": "light", "author": "Niels Jensen",
        "description": "Street lights flickering at night", "date": "2023-09-01", "long": 10.221986405203255, "lat": 56.14713121163033},
    {"id": 84, "status": "startet", "category": "road", "author": "Hans Jensen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-05-07", "long": 10.193514965729453, "lat": 56.1460156848605},
    {"id": 85, "status": "startet", "category": "hole", "author": "Karen Christensen",
        "description": "Numerous potholes on the road", "date": "2023-06-20", "long": 10.215314025312188, "lat": 56.14675518405969},
    {"id": 86, "status": "startet", "category": "park", "author": "Lars Olsen", "description": "Overgrown vegetation in the park",
        "date": "2024-03-03", "long": 10.187441184303185, "lat": 56.15282194018084},
    {"id": 87, "status": "startet", "category": "light", "author": "Mette Nielsen",
        "description": "Street lights flickering at night", "date": "2023-06-20", "long": 10.239100798026262, "lat": 56.14560700756995},
    {"id": 88, "status": "startet", "category": "road", "author": "Else Olsen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-09-18", "long": 10.228936215306984, "lat": 56.15337472897908},
    {"id": 89, "status": "startet", "category": "hole", "author": "Hans Madsen", "description": "Numerous potholes on the road",
        "date": "2023-05-08", "long": 10.236682426261209, "lat": 56.14225935432559},
    {"id": 90, "status": "startet", "category": "park", "author": "Mette Jensen", "description": "Overgrown vegetation in the park",
        "date": "2024-11-05", "long": 10.215344123437604, "lat": 56.14299351797265},
    {"id": 91, "status": "startet", "category": "light", "author": "Karen Jensen",
        "description": "Street lights flickering at night", "date": "2023-09-04", "long": 10.228217274556022, "lat": 56.14528493343268},
    {"id": 92, "status": "startet", "category": "road", "author": "Else Christensen",
        "description": "Cracks on the pavement causing hazard", "date": "2023-03-25", "long": 10.209257234905922, "lat": 56.14821599694763},
    {"id": 93, "status": "startet", "category": "hole", "author": "Niels Nielsen",
        "description": "Numerous potholes on the road", "date": "2022-04-11", "long": 10.17186101729069, "lat": 56.14662296751465},
    {"id": 94, "status": "startet", "category": "park", "author": "Mette Christensen",
        "description": "Overgrown vegetation in the park", "date": "2023-08-16", "long": 10.240118377293004, "lat": 56.14703899849747},
    {"id": 95, "status": "startet", "category": "light", "author": "Karen Christensen",
        "description": "Street lights flickering at night", "date": "2024-02-22", "long": 10.195672432095282, "lat": 56.15577664757686},
    {"id": 96, "status": "startet", "category": "road", "author": "Hans Nielsen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-02-27", "long": 10.238421596486222, "lat": 56.155877308756145},
    {"id": 97, "status": "startet", "category": "hole", "author": "Lars Jensen", "description": "Numerous potholes on the road",
        "date": "2023-08-30", "long": 10.216157238263134, "lat": 56.15206398070804},
    {"id": 98, "status": "startet", "category": "park", "author": "Mette Christensen",
        "description": "Overgrown vegetation in the park", "date": "2023-10-05", "long": 10.201314988888695, "lat": 56.15624341319451},
    {"id": 99, "status": "startet", "category": "light", "author": "Karen Christensen",
        "description": "Street lights flickering at night", "date": "2022-02-09", "long": 10.22287674366091, "lat": 56.14379785539066},
    {"id": 100, "status": "startet", "category": "road", "author": "Niels Jensen", "description": "Cracks on the pavement causing hazard",
        "date": "2022-05-14", "long": 10.204774188587775, "lat": 56.147930002246194},
    {"id": 101, "status": "startet", "category": "road", "author": "Niels Jensen",
        "description": "Cracks on the pavement causing hazard", "date": "2022-05-14", "long": 10.204774188587775, "lat": 56.147930002246194}
]

split_list = []


class Tip:
    def __init__(self, category):
        self.category = category
        self.list = list()

    def add_tip(self, tip):
        self.list.append(tip)

    def set_status(self, status):
        self.status = status

    def set_date(self, date):
        self.date = date

    def to_dict(self):
        return {
            "category": self.category,
            "tips": len(self.list),
            "date": get_oldest(self.list),
            "status": get_status_of_tip(self.list),
            "list": self.list
        }

    def __str__(self) -> str:
        return f"{self.category} with: {len(self.list)}"


def get_status_of_tip(list):
    least_done_status = "godkendt"
    for tip in list:
        status = tip["status"]
        if status == "uplanlagt":
            return status
        elif status == "startet":
            least_done_status = status
    return least_done_status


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


@app.route("/tips/<distance>", methods=["GET"])
def get_tips(distance):
    return_list = group_by_distance(distance)
    return_list = get_tips_as_dict(return_list)
    return make_response(jsonify(return_list, "200"))


def generate_tip_list():
    return_list = list()
    for tip in tip_list:
        t = Tip(tip["category"])
        t.set_status(tip["status"])
        t.add_tip(tip)
        return_list.append(t)

    tip_dicts = [tip.to_dict() for tip in return_list]
    return tip_dicts


def get_oldest(data):
    oldest = datetime.now()
    for tip in data:
        date = datetime.strptime(
            tip["date"], "%Y-%m-%d")
        if (date < oldest):
            oldest = date

    return oldest


@app.route("/tips/sort/<status>/<sorting>/<direction>/<distance>/<days>", methods=["GET"])
def sort_tips(status, sorting, direction, distance, days):
    dir = False
    if str(direction) == "up":
        dir = False
    elif str(direction) == "down":
        dir = True

    days = int(days)

    return_list = [tip for tip in tip_list if (
        datetime.now() - datetime.strptime(tip["date"], "%Y-%m-%d")).days <= days]

    print(return_list)

    return_list = group_by_distance(return_list, distance)

    status = str(status)
    if status != "all":
        return_list = filter_by_status(status, return_list)

    sorting = str(sorting)
    print("sorting by : " + str(sorting))

    if sorting == "date":
        return_list.sort(reverse=dir, key=lambda t: t.date)
    elif sorting == "category":
        return_list.sort(reverse=dir, key=lambda t: t.category)
    elif sorting == "status":
        return_list.sort(reverse=dir, key=lambda t: t.status)
    elif sorting == "ranking":
        return_list.sort(reverse=dir, key=lambda t: len(t.list))

    return_list = get_tips_as_dict(return_list)

    return make_response(jsonify(return_list, "200"))


def filter_by_status(status, data):
    return_list = list()
    for tip in data:
        if (tip.status == status):
            return_list.append(tip)
    return return_list


"""
Post todo handler adds a todo to the list

The client code imples a contract:
calling the server with POST on /todo should add the incoming todo to our todoList and return the object with an id
{id: <id>, todo: <todotext>}
"""


@app.route("/tip", methods=["GET", "POST"])
def post_tip():
    request_data = request.get_json()
    print(request_data)
    description = request_data["description"]
    category = request_data["category"]
    author = request_data["author"]
    status = request_data["status"]
    currentDate = date.today().strftime("%Y-%m-%d")
    longtitude = request_data["long"]
    latitude = request_data["lat"]
    if len(tip_list) < 1:
        new_id = 0
    else:
        new_id = tip_list[-1]["id"] + 1

    tip_list.append({"id": new_id, "status": status, "category": category, "author": author,
                    "description": description, "date": currentDate, "long": longtitude, "lat": latitude})
    print({"id": new_id, "status": status, "category": category, "author": author,
          "description": description, "date": currentDate, "long": longtitude, "lat": latitude})
    return make_response(jsonify({"id": new_id, "status": status, "category": category, "author": author, "description": description, "date": currentDate, "long": longtitude, "lat": latitude}), 200)


"""
Delete todo handler deletes the todo with a specific id (/todo/:id)
The client code imples a contract:
calling the server with DELETE on /todo should remove the todo with the provided id.
"""


@app.route("/tip/<path:id>", methods=["DELETE"])
def delete_tip(id):
    print(id)
    for i in range(len(tip_list)):
        if str(tip_list[i]['id']) == id:
            print("deleting  tip")
            del tip_list[i]
            break
    print(tip_list)
    return make_response("200")


@app.route("/tips/group/<distance>", methods=["GET"])
def group_tips(distance):
    return_list = group_by_distance(distance)
    return_list = get_tips_as_dict(return_list)
    return make_response(jsonify(return_list, "200"))


@app.route("/tips/split/<path:id>", methods=["PUT"])
def split_tip(id):
    split_list.append(int(id))
    print(split_list)
    return make_response("200")


@app.route("/tips/approve/<path:id>", methods=["PUT"])
def approve_tip(id):
    tip_list[int(id) - 1]["status"] = "godkendt"
    print(tip_list[int(id) - 1]["status"])
    return make_response("200")


@app.route("/tips/split", methods=["GET"])
def get_split_tip(id):
    return make_response(jsonify(split_list, "200"))


def get_tips_as_dict(list):
    tip_dicts = [tip.to_dict() for tip in list]
    return tip_dicts


def group_by_distance(tipList, distance):
    checked_list = list()
    return_list = list()
    for tip in reversed(tipList):
        if tip not in checked_list:
            t = Tip(tip["category"])
            t.add_tip(tip)
            if (tip["id"] not in split_list):
                for other_tip in tipList:
                    if tip == other_tip or other_tip in checked_list or other_tip["id"] in split_list:
                        continue
                    else:
                        if calc_dist(tip, other_tip) < float(distance) and same_category(tip, other_tip):
                            t.add_tip(other_tip)
                            checked_list.append(other_tip)
                        # print(f"grouping {tip} with {other_tip}")
            else:
                print("found split tip")
            t.set_status(get_status_of_tip(t.list))
            t.set_date(get_oldest(t.list))
            checked_list.append(tip)
            return_list.append(t)
    return return_list


def calc_dist(t1, t2):
    c1 = [t1["long"], t1["lat"]]
    c2 = [t2["long"], t2["lat"]]
    return geopy.distance.geodesic(c1, c2).meters


def same_category(t1, t2):
    if t1["category"] == t2["category"]:
        return True
    else:
        return False


@app.route("/<path:path>")
def send_static_files(path):
    return send_from_directory(staticDir, path)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)
