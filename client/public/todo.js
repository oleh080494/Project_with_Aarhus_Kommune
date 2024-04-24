//globals

let todoList = document.querySelector("ul");

let addButton = document.getElementById("addButton");

let currentMarker;

const key = "PR3R7lVXPeqogGsuGs6t";

var map = L.map("map").setView([56.149667, 10.18], 12);
L.tileLayer(
  `https://api.maptiler.com/maps/streets-v2/{z}/{x}/{y}.png?key=${key}`,
  {
    tileSize: 512,
    zoomOffset: -1,
    minZoom: 1,
    attribution:
      '\u003ca href="https://www.maptiler.com/copyright/" target="_blank"\u003e\u0026copy; MapTiler\u003c/a\u003e \u003ca href="https://www.openstreetmap.org/copyright" target="_blank"\u003e\u0026copy; OpenStreetMap contributors\u003c/a\u003e',
    crossOrigin: true,
  }
).addTo(map);

var startetMarker = L.icon({
  iconUrl: "/static/images/startet.png", // Path to your custom PNG image
  iconSize: [25, 30], // Size of the image
  iconAnchor: [12, 30], // Point of the icon which will correspond to marker's location
  popupAnchor: [0, -30], // Point from which the popup should open relative to the iconAnchor
});

var uplanlagtMarker = L.icon({
  iconUrl: "/static/images/uplanlagt.png", // Path to your custom PNG image
  iconSize: [25, 30], // Size of the image
  iconAnchor: [12, 30], // Point of the icon which will correspond to marker's location
  popupAnchor: [0, -30], // Point from which the popup should open relative to the iconAnchor
});

var godkendtMarker = L.icon({
  iconUrl: "/static/images/godkendt.png", // Path to your custom PNG image
  iconSize: [25, 30], // Size of the image
  iconAnchor: [12, 30], // Point of the icon which will correspond to marker's location
  popupAnchor: [0, -30], // Point from which the popup should open relative to the iconAnchor
});

let marker = L.marker([56.16265242067542, 10.147376098763688], {
  icon: godkendtMarker,
}).addTo(map);
marker.bindPopup("<b>Borgertip</b><br>Her er der et kæmpe hul i vejen");

groupTipsOnMap(500);
generateTipList();

async function loadMap() {
  data = await getTipsFromServer("/tips/500");
  placeTipsOnMap(data);
}

function onMapClick(e) {
  modal.style.display = "block";
  let marker = L.marker(e.latlng, {
    icon: uplanlagtMarker,
  });
  currentMarker = marker;
}

addButton.addEventListener("click", function () {
  // Get the values from the input fields
  let category = document.getElementById("category").value;
  let description = document.getElementById("description").value;
  let author = document.getElementById("author").value;

  // Add a marker to the map with the provided title and description
  currentMarker.addTo(map);
  currentMarker
    .bindPopup(`<b>${category}</b><br>${description}<br> Insendt af ${author}`)
    .openPopup();
  console.log(currentMarker.getLatLng());

  addNewTip(
    category,
    description,
    author,
    currentMarker.getLatLng().lat,
    currentMarker.getLatLng().lng
  );

  // Close the modal
  modal.style.display = "none";

  // Clear the input fields
  document.getElementById("category").value = "";
  document.getElementById("description").value = "";
  document.getElementById("author").value = "";

  //Updates the tip list
  generateTipList();
  placeNumbersOnMap();
});

async function placeNumbersOnMap() {
  let tipList = await getTipsFromServer("/tips");
  let uplanlagtItems = tipList.filter((item) => item.status === "uplanlagt");
  let uplanlagtCount = uplanlagtItems.length;
  let uplanlagtCountElement = document.getElementById("uplanlagtCount");
  uplanlagtCountElement.innerHTML = uplanlagtCount;

  let startetItems = tipList.filter((item) => item.status === "startet");
  let startetCount = startetItems.length;
  let startetCountElement = document.getElementById("startetCount");
  startetCountElement.innerHTML = startetCount;

  let godkendtItems = tipList.filter((item) => item.status === "godkendt");
  let godkendtCount = godkendtItems.length;
  let godkendtCountElement = document.getElementById("godkendtCount");
  godkendtCountElement.innerHTML = godkendtCount;
}

async function addNewTip(category, description, author, lat, long) {
  try {
    let tipReturned = await postTipToServer({
      status: "uplanlagt",
      category: category,
      description: description,
      author: author,
      lat: lat,
      long: long,
    });
    console.log(tipReturned);
  } catch (err) {
    console.log(err);
  }
}

async function postTipToServer(data = {}) {
  const response = await fetch("/tip", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify(data),
  });
  //We add this additional fail condition to capture connection issues
  if (!response.ok) {
    throw new Error(`Connection failed with status code ${response.status}`);
  }
  return await response.json();
}

async function placeTipsOnMap(tipList) {
  try {
    tipList.forEach((tip) => {
      let list = tip["list"];
      let status = list[0].status;
      text = `<b>${list[0].category}</b><br class="markerDescription">${list[0].description}</br> insendt af ${list[0].author}`;
      console.log(status);
      if (status == "startet") {
        let marker = L.marker([list[0].lat, list[0].long], {
          icon: startetMarker,
        }).addTo(map);
        marker.bindPopup(text);
      } else if (status == "uplanlagt") {
        let marker = L.marker([list[0].lat, list[0].long], {
          icon: uplanlagtMarker,
        }).addTo(map);
        marker.bindPopup(text);
      } else {
        let marker = L.marker([list[0].lat, list[0].long], {
          icon: godkendtMarker,
        }).addTo(map);
        marker.bindPopup(text);
      }

      /*
      text = `<div class="container-fluid">
      <div class="row">
          <div class="col-6" id="test1">
              <div class="row">
                  <p>hej</p>
              </div>
          </div>
          <div class="col-6" id="test2">
              <div class="row">
                  <p>farvel</p>
              </div>
          </div>
      </div>
  </div>`;
      */
    });
  } catch (err) {
    console.log(err);
  }
}

async function getTipsFromServer(url) {
  const response = await fetch(url, {
    method: "GET",
    headers: {
      Accept: "application/json",
    },
  });
  //We add this additional fail condition to capture connection issues
  if (!response.ok) {
    throw new Error(`Connection failed with status code ${response.status}`);
  }
  let data = await response.json();
  return data[0];
}

/*
async function generateTipList() {
  let tips = await getTipsFromServer();
  let tipsList = document.getElementById("tipsList");
  tipsList.innerHTML = "";
  tips.forEach((tip) => {
    let tipItem = document.createElement("li");
    tipItem.classList.add("tip");
    tipItem.innerHTML = `<b>${tip.category}</b><b>${tip.description}<b>Insendt af ${tip.author}`;
    console.log("Added list item");
    tipsList.appendChild(tipItem);
  });
}
*/

async function groupTipsOnMap(dist) {
  data = await getTipsFromServer("/tips/group/" + dist.toString());
  placeTipsOnMap(data);
}

async function generateTipList() {
  let tips = await getTipsFromServer("/tips/500");

  let tipsList = document.getElementById("tipsList");
  tipsList.innerHTML = "";

  tips.forEach((tip) => {
    let list = tip["list"];
    let tipItem = document.createElement("li");
    tipItem.classList.add("tip");
    tipItem.style.height = "60px";



  let infoDiv = document.createElement("div");
  infoDiv.classList.add("info-div");

  let categorySpan = document.createElement("span");
  categorySpan.classList.add("category");
  categorySpan.textContent = list[0].category;
  infoDiv.appendChild(categorySpan);


  let statusSpan = document.createElement("span");
  statusSpan.classList.add("status");
  statusSpan.textContent = list[0].status;
  infoDiv.appendChild(statusSpan);
  
  tipItem.appendChild(infoDiv);


    let tabsContainer = document.createElement("div");
    tabsContainer.classList.add("tabs-container");
    tabsContainer.style.display = "flex";
    tabsContainer.style.display = "none";
    
    for (let i = 0; i < list.length; i++) {
      let tab = document.createElement("div");
      tab.classList.add("tab");
      tab.textContent = `BorgerTip ${i + 1}`;
      tab.addEventListener("click", (event) => {
        event.stopPropagation(); 
        detailsDiv.innerHTML = 
        `<div class="description" id="descriptionBox"><b>${list[i].description}<b></div> - Insendt af ${list[i].author}`;
      });
      tabsContainer.appendChild(tab);
    }
    tipItem.appendChild(tabsContainer);

    let detailsDiv = document.createElement("div");
    detailsDiv.classList.add("details");
    detailsDiv.style.display = "none";
    detailsDiv.innerHTML = `<div class="description" id="descriptionBox"><b>${list[0].description}<b></div> - Insendt af ${list[0].author}`;
    tipItem.appendChild(detailsDiv);

    

// Add a click event listener to the toggleButton
infoDiv.addEventListener("click", function() {
  detailsDiv.style.display = detailsDiv.style.display == "none" ? "block" : "none";
  tabsContainer.style.display = tabsContainer.style.display == "none" ? "flex" : "none"; // Toggle tabs visibility
  
  tipItem.classList.toggle("tip-item-clicked");
  if (detailsDiv.style.display == "block") {
    tipItem.classList.add("tip-item-clicked");
    tipItem.classList.remove("tip-item-closed");
    tipItem.style.height = "200px";
  } else {
    tipItem.classList.add("tip-item-closed");
    tipItem.classList.remove("tip-item-clicked");
    tipItem.style.height = "60px";
  }
});

    tipsList.appendChild(tipItem);
  });
}


map.on("click", onMapClick);
placeNumbersOnMap();

// Get the modal
var modal = document.getElementById("myModal");

// Get the button that opens the modal
var btn = document.getElementById("myBtn");

// Get the <span> element that closes the modal
var span = document.getElementsByClassName("close")[0];
var cancel = document.getElementById("cancelButton");
// When the user clicks on <span> (x), close the modal
span.onclick = function () {
  modal.style.display = "none";
};
cancel.onclick = function () {
  modal.style.display = "none";
};

// When the user clicks anywhere outside of the modal, close it
window.onclick = function (event) {
  if (event.target == modal) {
    modal.style.display = "none";
  }
};
