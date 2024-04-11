//globals

let todoList = document.querySelector("ul");

let addButton = document.getElementById("addButton");

let currentMarker;

const key = 'PR3R7lVXPeqogGsuGs6t';


var map = L.map('map').setView([56.149667, 10.18000], 12);
L.tileLayer(`https://api.maptiler.com/maps/streets-v2/{z}/{x}/{y}.png?key=${key}`, {
    tileSize: 512,
    zoomOffset: -1,
    minZoom: 1,
    attribution: "\u003ca href=\"https://www.maptiler.com/copyright/\" target=\"_blank\"\u003e\u0026copy; MapTiler\u003c/a\u003e \u003ca href=\"https://www.openstreetmap.org/copyright\" target=\"_blank\"\u003e\u0026copy; OpenStreetMap contributors\u003c/a\u003e",
    crossOrigin: true
}).addTo(map);



let marker = L.marker([56.16265242067542, 10.147376098763688]).addTo(map);
marker.bindPopup("<b>Borgertip</b><br>Her er der et kæmpe hul i vejen<br>Indsendt af Thomas");

function onMapClick(e) {
    modal.style.display = "block";
    let marker = L.marker(e.latlng);
    currentMarker = marker;
}

addButton.addEventListener("click",function(){
    // Get the values from the input fields
    let category = document.getElementById('category').value;
    let description = document.getElementById('description').value;
    let author = document.getElementById('author').value;

    // Add a marker to the map with the provided title and description
    currentMarker.addTo(map);
    currentMarker.bindPopup(`<b>${category}</b><br>${description}<br>${"Indsendt af" +name}`).openPopup();
    console.log(currentMarker.getLatLng())

    addNewTip(category, description, author, currentMarker.getLatLng().lat, currentMarker.getLatLng().lng)

    // Close the modal
    modal.style.display = "none";

    // Clear the input fields
    document.getElementById('category').value = "";
    document.getElementById('description').value = "";
    document.getElementById('author').value = "";
});


async function addNewTip(category, description, author, lat, lng){
  try {
    let tipReturned = await postTipToServer({"category":category, "description":description, "author":author, "lat":lat, "lng":lng})
    appendTipToList(tipReturned)
  } catch(err) {
    console.log(err)
  }
}

async function postTipToServer(data = {}){
  const response = await fetch('/tip', {
      method: "POST",
      headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
      },
      body: JSON.stringify(data)
  })
  //We add this additional fail condition to capture connection issues
  if (!response.ok) {
      throw new Error(`Connection failed with status code ${response.status}`)
  }
  return await response.json()
}



map.on('click', onMapClick);

// Get the modal
var modal = document.getElementById("myModal");

// Get the button that opens the modal
var btn = document.getElementById("myBtn");

// Get the <span> element that closes the modal
var span = document.getElementsByClassName("close")[0];

// When the user clicks on <span> (x), close the modal
span.onclick = function () {
    modal.style.display = "none";
}

// When the user clicks anywhere outside of the modal, close it
window.onclick = function (event) {
    if (event.target == modal) {
        modal.style.display = "none";
    }
}

fetch("localhost:8080/tips")
  .then((response) => response.json())
  .then((json) => console.log(json));
