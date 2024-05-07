//globals

let todoList = document.querySelector("ul");

let tipList;
let markers = [];

let prevSort = document.getElementById("sortByDate");

let sortingStatus = "all";
let sortingBy = "date";
let sortingDirection = "down";
let sortingRange = "500";
let sortingDateRange = "100";

let addButton = document.getElementById("addButton");

let markerMap;

let currentMarker;

let prevTab;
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

reloadMap().then(() => {
  placeNumbersOnMap();
});

generateSideBarActionListeners();
generateSortingActionListeners();

async function reloadMap() {
  let tipUrl = `/tips/sort/${sortingStatus}/${sortingBy}/${sortingDirection}/${sortingRange}/${sortingDateRange}`;
  tipList = await getTipsFromServer(tipUrl);
  console.log(tipList);
  generateTipList();
  reloadMarkers();
}

function generateSortingActionListeners() {
  let sortByDate = document.getElementById("sortByDate");
  let sortByRank = document.getElementById("sortByRank");
  let sortByStatus = document.getElementById("sortByStatus");
  let sortByTitle = document.getElementById("sortByTitle");
  let arrowIcon1 = document.getElementById("arrowIcon1");
  let arrowIcon2 = document.getElementById("arrowIcon2");
  let arrowIcon3 = document.getElementById("arrowIcon3");
  let arrowIcon4 = document.getElementById("arrowIcon4");

  sortByDate.addEventListener("click", function () {
    updateSorting("date");
    prevSort.classList.remove("currentSort");
    sortByDate.classList.add("currentSort");
    prevSort = sortByDate;
    reloadMap();
  });
  sortByRank.addEventListener("click", function () {
    updateSorting("ranking");
    prevSort.classList.remove("currentSort");
    sortByRank.classList.add("currentSort");
    prevSort = sortByRank;
    reloadMap();
  });
  sortByStatus.addEventListener("click", function () {
    updateSorting("status");
    prevSort.classList.remove("currentSort");
    sortByStatus.classList.add("currentSort");
    prevSort = sortByStatus;
    reloadMap();
  });
  sortByTitle.addEventListener("click", function () {
    updateSorting("category");
    prevSort.classList.remove("currentSort");
    sortByTitle.classList.add("currentSort");
    prevSort = sortByTitle;
    reloadMap();
  });
}

function updateSorting(by) {
  if (sortingBy === by) {
    if (sortingDirection === "up") {
      sortingDirection = "down";
    } else {
      sortingDirection = "up";
    }
  } else {
    sortingBy = by;
  }
}

function generateSideBarActionListeners() {
  let alle = document.getElementById("alle-button");
  alle.addEventListener("click", function () {
    sortingStatus = "all";
    console.log("sorting by" + sortingStatus);
    reloadMap();
  });

  let uplanlagt = document.getElementById("uplanlagt");
  uplanlagt.addEventListener("click", function () {
    sortingStatus = "uplanlagt";
    console.log("sorting by" + sortingStatus);
    reloadMap();
  });

  let godkendt = document.getElementById("godkendt");
  godkendt.addEventListener("click", function () {
    sortingStatus = "godkendt";
    console.log("sorting by" + sortingStatus);
    reloadMap();
  });

  let startet = document.getElementById("startet");
  startet.addEventListener("click", function () {
    sortingStatus = "startet";
    console.log("sorting by" + sortingStatus);
    reloadMap();
  });
}

function onMapClick(e) {
  modal.style.display = "block";
  let marker = L.marker(e.latlng, {
    icon: uplanlagtMarker,
  });
  currentMarker = marker;
  currentMarker.addTo(map);
  document.getElementById("errorMessage").style.display = "none";
}

addButton.addEventListener("click", function () {
  // Get the values from the input fields
  let category = document.getElementById("category").value;
  let description = document.getElementById("description").value;
  let author = document.getElementById("author").value;

  if (author == "" || description == "" || category == "") {
    document.getElementById("errorMessage").style.display = "block";
    return;
  } else {
    document.getElementById("errorMessage").style.display = "none";
  }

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
  document.getElementById("category").value = "lys";
  document.getElementById("description").value = "";
  document.getElementById("author").value = "";

  //Updates the tip list
  reloadMap();
});

function placeNumbersOnMap() {
  let alleCount = tipList.length;
  let alleCountElement = document.getElementById("alle");
  alleCountElement.innerHTML = alleCount;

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

async function placeTipsOnMap() {
  try {
    tipList.forEach((tip) => {
      let list = tip["list"];
      let status = tip["status"];
      let formattedDate = formatDate(tip["date"]);
      text = createPopUpHTML(
        tip["category"],
        list[0].description,
        list[0].author,
        tip["status"],
        formattedDate
      );
      let marker;
      if (status == "startet") {
        marker = L.marker([list[0].lat, list[0].long], {
          icon: startetMarker,
        }).bindPopup(text);
      } else if (status == "uplanlagt") {
        marker = L.marker([list[0].lat, list[0].long], {
          icon: uplanlagtMarker,
        }).bindPopup(text);
      } else {
        marker = L.marker([list[0].lat, list[0].long], {
          icon: godkendtMarker,
        }).bindPopup(text);
      }
      markers.push(marker);
    });
    markers.forEach((marker) => {
      map.addLayer(marker);
    });
  } catch (err) {
    console.log(err);
  }
}

function formatDate(dateString) {
  let date = new Date(dateString);
  let options = { day: "numeric", month: "long", year: "numeric" };
  return date.toLocaleDateString("en-US", options);
}

function createPopUpHTML(category, description, author, status, date) {
  text = `<div class="container-fluid" style="width: 500px; ">
  <div class="row">
      <div class="col-4">
          <div class="row">
              <p>${category}</p>
          </div>
      </div>
      <div class="col-8">
          <div class="row">
              <p>${date}</p>
          </div>
      </div>
  </div>
  <div class="row imageRow" id="tipBubble">
      <div class="col-7">
          <div class="row">
              <p>${description}</p>
          </div>
      </div>
      <div class="col-5">
          <div class="row">
            <img id="markerImg" src="static/images/park.png" alt="Park Image">
          </div>
      </div>
  </div>
  <div class="row" id="tipBubble">
      <div class="col-8">
          <div class="row">
              <p>- ${author}</p>
          </div>
      </div>
      <div class="col-4">
          <div class="row">
              <button type="button" class="btn btn-success" id="markerBtn">Send videre</button>
          </div>
      </div>
  </div>
</div>`;
  return text;
}

function findMarker(lat, long) {
  let marker = markers.find((marker) => {
    let markerLat = marker.getLatLng().lat;
    let markerLong = marker.getLatLng().lng;
    return markerLat === lat && markerLong === long;
  });
  return marker;
}

function reloadMarkers() {
  markers.forEach((marker) => {
    map.removeLayer(marker);
  });
  markers = [];

  console.log(markers);

  placeTipsOnMap();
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

async function groupTipsOnMap(dist) {
  data = await getTipsFromServer("/tips/group/" + dist.toString());
  placeTipsOnMap(data);
}

function generateTipList() {
  let tipsList = document.getElementById("tipsList");
  tipsList.innerHTML = "";
  tipList.forEach((tip) => {
    let list = tip["list"];
    let tipItem = document.createElement("li");
    tipItem.classList.add("tip");
    tipItem.style.height = "60px";
    let tipRow = document.createElement("div");
    tipRow.classList.add("row");

    let text = `<div class="row tipInfo info-div">
        <div class="col-2 tipData text-center" style="margin-top:15px;">
            <p>${list.length}</p>
        </div>
        <div class="col-4 tipDate text-center">
            <p class="tipDate" style="margin-top:15px;">${formatDate(
              tip["date"]
            )}</p>
        </div>
        <div class="col-3 tipCategory text-center" style="margin-top:15px;">
            <p>${tip["category"]}</p>
        </div>
        <div class="col-3 tipStatus text-center" ></div>
    </div>
    <div class="row">
            <div class="col-12 tabs"></div>
    </div>
    <div class="row underTip">
        <div class="row"></div>
    </div>
    <div class="row tipActions">
            <div class="col-12">
              <button type="button" class="btn btn-warning btn-sm sendBtn">Send videre</button>
              <button type="button" class="btn btn-danger btn-sm splitBtn">Split</button>
              <button type="button" class="btn btn-primary btn-sm approveAllBtn" >Godkend alle</button>
              <button type="button" class="btn btn-success btn-sm approveBtn">Godkend</button>
            </div>
    </div>`;

    tipItem.innerHTML = text;

    let infoDiv = tipItem.querySelector(".tipInfo");

    let tipStatus = tipItem.querySelector(".tipStatus");

    if (tip["status"] === "uplanlagt") {
      let uplanlagtIcon = document.createElement("img");
      uplanlagtIcon.src = "../static/images/uplanlagt.png";
      uplanlagtIcon.classList.add("uplanlagtIcon");
      tipStatus.appendChild(uplanlagtIcon);
    } else if (tip["status"] === "startet") {
      let startetIcon = document.createElement("img");
      startetIcon.src = "../static/images/startet.png";
      startetIcon.classList.add("startetIcon");
      tipStatus.appendChild(startetIcon);
    } else {
      let godkendtIcon = document.createElement("img");
      godkendtIcon.src = "../static/images/godkendt.png";
      godkendtIcon.classList.add("godkendtIcon");
      tipStatus.appendChild(godkendtIcon);
    }
    //statusSpan.textContent = tip["status"];
    //tipItem.appendChild(statusSpan);

    let tabsContainer = tipItem.querySelector(".tabs");
    tabsContainer.classList.add("tabs-container");
    tabsContainer.style.display = "flex";
    tabsContainer.style.display = "none";

    for (let i = 0; i < list.length; i++) {
      let tab = document.createElement("div");

      tab.classList.add("tab");
      tab.setAttribute("id", list[i].id);
      tab.textContent = `BorgerTip ${i + 1}`;
      if (i == 0) {
        tab.classList.add("currentTab");
      }
      tab.addEventListener("click", (event) => {
        tabsContainer
          .querySelector(".currentTab")
          .classList.remove("currentTab");
        event.stopPropagation();
        tab.classList.add("currentTab");
        prevTab = tab;
        detailsDiv.innerHTML = `<div class="context"><div class="description" id="descriptionBox"><b>${list[i].description}<b></div> <div class="date">Date: ${list[i].date}</div></div><div class="author">   - Indsendt af ${list[i].author} </div>`;
        if (list[i].status === "uplanlagt") {
          let uplanlagtIcon = document.createElement("img");
          uplanlagtIcon.src = "../static/images/uplanlagt.png";
          uplanlagtIcon.classList.add("uplanlagtIcon");
          tipStatus.appendChild(uplanlagtIcon);
        } else if (list[i].status === "startet") {
          let startetIcon = document.createElement("img");
          startetIcon.src = "../static/images/startet.png";
          startetIcon.classList.add("startetIcon");
          tipStatus.appendChild(startetIcon);
        } else {
          let godkendtIcon = document.createElement("img");
          godkendtIcon.src = "../static/images/godkendt.png";
          godkendtIcon.classList.add("godkendtIcon");
          tipStatus.appendChild(godkendtIcon);
        }
      });
      tabsContainer.appendChild(tab);
    }

    let detailsDiv = tipItem.querySelector(".underTip");
    detailsDiv.classList.add("details");
    detailsDiv.style.display = "none";
    detailsDiv.innerHTML = `<div class="context"><div class="description" id="descriptionBox"><b>${list[0].description}<b></div> <div class="date">Date: ${list[0].date}</div></div><div class="author">   - Indsendt af ${list[0].author} </div>`;

    // Add a click event listener to the toggleButton
    infoDiv.addEventListener("click", function () {
      if (detailsDiv.style.display == "none") {
        findMarker(list[0].lat, list[0].long).openPopup();
        map.flyTo([list[0].lat, list[0].long], 14, { duration: 1 });
      }
      detailsDiv.style.display =
        detailsDiv.style.display == "none" ? "block" : "none";
      tabsContainer.style.display =
        tabsContainer.style.display == "none" ? "flex" : "none"; // Toggle tabs visibility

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

    tipItem.querySelector(".sendBtn").addEventListener("click", function () {
      let id = tipItem.querySelector(".currentTab").getAttribute("id");
      console.log("send");
      deleteTip(id);
    });

    tipItem.querySelector(".splitBtn").addEventListener("click", function () {
      let id = tipItem.querySelector(".currentTab").getAttribute("id");
      console.log("split");
      splitTip(id);
    });

    tipItem
      .querySelector(".approveAllBtn")
      .addEventListener("click", function () {
        console.log("approve all");
        let tips = tipItem.querySelectorAll(".tab");
        tips.forEach((tip) => {
          approveTip(tip.getAttribute("id"));
        });
      });

    tipItem.querySelector(".approveBtn").addEventListener("click", function () {
      let id = tipItem.querySelector(".currentTab").getAttribute("id");
      console.log("approve");
      approveTip(id);
    });

    tipsList.appendChild(tipItem);
  });
}

async function deleteTip(tipId) {
  try {
    const response = await fetch(`/tip/${tipId}`, {
      method: "DELETE",
    });

    if (response.ok) {
      // The tip was deleted successfully
      console.log("Tip deleted successfully");
    } else {
      // Deleting the tip failed
      console.error("Failed to delete the tip");
    }
  } catch (error) {
    console.error("An error occurred while deleting the tip:", error);
  }
}

async function splitTip(tipId) {
  try {
    // Send a request to the server to split the tip
    const response = await fetch(`/tips/split/${tipId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
    });

    if (response.ok) {
      // Splitting the tip was successful
      console.log("Tip split successfully");
    } else {
      // Splitting the tip failed
      console.error("Failed to split the tip");
    }
  } catch (error) {
    console.error("An error occurred while splitting the tip:", error);
  }
}

async function approveTip(tipId) {
  try {
    const response = await fetch(`/tips/approve/${tipId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
    });

    if (!response.ok) {
      throw new Error("Failed to approve tip");
    }

    // Handle the response or perform any other necessary actions
    // ...
  } catch (error) {
    console.error(error);
  }
  console.log(tipList);
}

async function getSplitTips() {
  try {
    const response = await fetch("/tips/split", {
      method: "GET",
      headers: {
        Accept: "application/json",
      },
    });
    if (!response.ok) {
      throw new Error("Failed to fetch split tips from the server");
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error(error);
    return [];
  }
}

//dropdown menu
let settingsButton = document.getElementById("settingsButton");
let dropdownContent = document.getElementById("dropdownContent");
let saveButton = document.getElementById("saveButton");

settingsButton.addEventListener("click", function (event) {
  event.stopPropagation();
  if (dropdownContent.style.display == "block") {
    dropdownContent.style.display = "none";
    console.log("menu closed");
  } else {
    dropdownContent.style.display = "block";
    console.log("menu opened");
  }
});

saveButton.addEventListener("click", function () {
  dropdownContent.style.display = "none";
  let distance = document.getElementById("distanceValue").textContent;
  let dateRange = document.getElementById("dateValue").textContent;
  sortingRange = distance;
  sortingDateRange = dateRange;
  reloadMap().then(() => {
    placeNumbersOnMap();
  });
});

document.addEventListener("click", function (event) {
  if (
    !dropdownContent.contains(event.target) &&
    event.target !== settingsButton
  ) {
    dropdownContent.style.display = "none";
  }
});

//sliders
var distanceSlider = document.getElementById("distanceSlider");
var distanceValue = document.getElementById("distanceValue");
var dateSlider = document.getElementById("dateSlider");
var dateValue = document.getElementById("dateValue");

function updateValueDisplay(slider, display) {
  display.textContent = slider.value;
}

updateValueDisplay(distanceSlider, distanceValue);
updateValueDisplay(dateSlider, dateValue);

distanceSlider.addEventListener("input", function () {
  updateValueDisplay(distanceSlider, distanceValue);
  /* er ikk sikker på hvordan man ændrer backend værdier med sliders
  sortingRange = distanceValue;
  console.log(sortingRange);
  reloadMap();
  */
});

dateSlider.addEventListener("input", function () {
  updateValueDisplay(dateSlider, dateValue);
});

map.on("click", onMapClick);

// Get the modal
var modal = document.getElementById("myModal");

// Get the button that opens the modal
var btn = document.getElementById("myBtn");

// Get the <span> element that closes the modal
var span = document.getElementsByClassName("close")[0];
var cancel = document.getElementById("cancelModalButton");

// When the user clicks on <span> (x), close the modal

closeModal.onclick = function () {
  modal.style.display = "none";
};
span.onclick = function () {
  modal.style.display = "none";
  map.removeLayer(currentMarker);
};
cancel.onclick = function () {
  modal.style.display = "none";
  map.removeLayer(currentMarker);
};

// When the user clicks anywhere outside of the modal, close it
window.onclick = function (event) {
  if (event.target == modal) {
    modal.style.display = "none";
  }
};
