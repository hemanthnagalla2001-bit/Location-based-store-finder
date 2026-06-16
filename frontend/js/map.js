// Leaflet map setup: store markers, clustering, and the user location marker.

const CATEGORY_COLORS = {
  Grocery: "#2e7d32",
  Pharmacy: "#c62828",
  Electronics: "#1565c0",
  Clothing: "#6a1b9a",
  Restaurant: "#ef6c00",
  "Coffee Shop": "#795548",
  Hardware: "#455a64",
  Fitness: "#00897b",
  Bookstore: "#ad1457",
  "Department Store": "#283593",
};

const StoreMap = (() => {
  const map = L.map("map").setView([43.6532, -79.3832], 11);

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "&copy; OpenStreetMap contributors",
    maxZoom: 19,
  }).addTo(map);

  const clusterGroup = L.markerClusterGroup();
  map.addLayer(clusterGroup);

  const markersById = new Map();
  let userMarker = null;

  function buildPopupHtml(store) {
    const distance = store.distanceKm != null ? `${store.distanceKm} km away` : "";
    return `
      <div class="store-popup">
        <h3>${store.storeName}</h3>
        <p class="popup-category">${store.category}</p>
        <p>${store.address}, ${store.city}</p>
        <p>Rating: ${store.rating ?? "N/A"} / 5</p>
        ${distance ? `<p class="popup-distance">${distance}</p>` : ""}
        <p class="popup-hours">${store.openingHours || ""}</p>
      </div>
    `;
  }

  function colorForCategory(category) {
    return CATEGORY_COLORS[category] || "#37474f";
  }

  function renderStores(stores) {
    clusterGroup.clearLayers();
    markersById.clear();

    stores.forEach((store) => {
      const marker = L.circleMarker([store.latitude, store.longitude], {
        radius: 8,
        fillColor: colorForCategory(store.category),
        fillOpacity: 0.85,
        color: "#ffffff",
        weight: 1,
      });
      marker.bindPopup(buildPopupHtml(store));
      marker.storeId = store.id;
      markersById.set(store.id, marker);
      clusterGroup.addLayer(marker);
    });
  }

  function focusStore(store) {
    map.setView([store.latitude, store.longitude], 15);
    const marker = markersById.get(store.id);
    if (marker) {
      marker.openPopup();
    }
  }

  function setUserLocation(lat, lng) {
    if (userMarker) {
      map.removeLayer(userMarker);
    }
    userMarker = L.circleMarker([lat, lng], {
      radius: 9,
      fillColor: "#1976d2",
      fillOpacity: 1,
      color: "#ffffff",
      weight: 2,
    }).addTo(map);
    userMarker.bindPopup("You are here").openPopup();
    map.setView([lat, lng], 13);
  }

  return { renderStores, focusStore, setUserLocation };
})();
