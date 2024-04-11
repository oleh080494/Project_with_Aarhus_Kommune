/*
* The following use Javascript promise (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) together with the async/await keywords. Understanding promises and uses of the async/await keywords:https://www.geeksforgeeks.org/difference-between-promise-and-async-await-in-node-js/
* We use the Fetch API (https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) to talk to the server
* Note: We could also use the common "fat arrow" (https://www.freecodecamp.org/news/when-and-why-you-should-use-es6-arrow-functions-and-when-you-shouldnt-3d851d7f0b26/) notation for our anonymous functions, but it makes the code less readable.
*/

//globals

let todoList = document.querySelector("ul")

const key = 'PR3R7lVXPeqogGsuGs6t'

var map = L.map('map').setView([56.149667, 10.20389], 13);
L.tileLayer(`https://api.maptiler.com/maps/streets-v2/{z}/{x}/{y}.png?key=${key}`,{ //style URL
    tileSize: 512,
    zoomOffset: -1,
    minZoom: 1,
    attribution: "\u003ca href=\"https://www.maptiler.com/copyright/\" target=\"_blank\"\u003e\u0026copy; MapTiler\u003c/a\u003e \u003ca href=\"https://www.openstreetmap.org/copyright\" target=\"_blank\"\u003e\u0026copy; OpenStreetMap contributors\u003c/a\u003e",
    crossOrigin: true
    }).addTo(map);

let marker = L.marker([56.16265242067542, 10.147376098763688]).addTo(map)
marker.bindPopup("<b>Borgertip</b><br>Her er der et kæmpe hul i vejen")

function onMapClick(e) {
    modal.style.display = "block";
    let marker = L.marker(e.latlng, draggable = true).addTo(map)
    marker.bindPopup("<b>Borgertip</b><br>Her er der et kæmpe hul i vejen")
}

map.on('click', onMapClick);


// Get the modal
var modal = document.getElementById("myModal");

// Get the button that opens the modal
var btn = document.getElementById("myBtn");

// Get the <span> element that closes the modal
var span = document.getElementsByClassName("close")[0];

// When the user clicks on the button, open the modal


// When the user clicks on <span> (x), close the modal
span.onclick = function() {
  modal.style.display = "none";
}

// When the user clicks anywhere outside of the modal, close it
window.onclick = function(event) {
  if (event.target == modal) {
    modal.style.display = "none";
  }
}
