// Application state and UI wiring: filters, results list, geolocation.

const state = {
  stores: [],
  userLocation: null,
};

const searchInput = document.getElementById("search-input");
const categoryFilter = document.getElementById("category-filter");
const cityFilter = document.getElementById("city-filter");
const ratingFilter = document.getElementById("rating-filter");
const radiusFilter = document.getElementById("radius-filter");
const locateBtn = document.getElementById("locate-btn");
const storeList = document.getElementById("store-list");
const resultCount = document.getElementById("result-count");
const detailPanel = document.getElementById("store-detail");
const detailContent = document.getElementById("store-detail-content");
const closeDetailBtn = document.getElementById("close-detail");

function populateCategoryOptions() {
  Object.keys(CATEGORY_COLORS).forEach((category) => {
    const option = document.createElement("option");
    option.value = category;
    option.textContent = category;
    categoryFilter.appendChild(option);
  });
}

function populateCityOptions(stores) {
  const cities = [...new Set(stores.map((store) => store.city))].sort();
  cityFilter.innerHTML = '<option value="">All cities</option>';
  cities.forEach((city) => {
    const option = document.createElement("option");
    option.value = city;
    option.textContent = city;
    cityFilter.appendChild(option);
  });
}

function applyClientFilters(stores) {
  const category = categoryFilter.value;
  const city = cityFilter.value;
  const minRating = parseFloat(ratingFilter.value) || 0;

  return stores.filter((store) => {
    if (category && store.category !== category) return false;
    if (city && store.city !== city) return false;
    if (minRating && store.rating < minRating) return false;
    return true;
  });
}

function renderResults(stores) {
  state.stores = stores;
  resultCount.textContent = `(${stores.length})`;
  storeList.innerHTML = "";

  stores.forEach((store) => {
    const item = document.createElement("li");
    item.className = "store-list-item";
    item.innerHTML = `
      <div class="store-list-name">${store.storeName}</div>
      <div class="store-list-meta">${store.category} &middot; ${store.city}</div>
      <div class="store-list-meta">
        ${"★"} ${store.rating ?? "N/A"}
        ${store.distanceKm != null ? `&middot; ${store.distanceKm} km` : ""}
      </div>
    `;
    item.addEventListener("click", () => selectStore(store));
    storeList.appendChild(item);
  });

  StoreMap.renderStores(stores);
}

function selectStore(store) {
  StoreMap.focusStore(store);
  showStoreDetail(store);
}

function showStoreDetail(store) {
  const distance = store.distanceKm != null ? `<p><strong>Distance:</strong> ${store.distanceKm} km</p>` : "";
  detailContent.innerHTML = `
    <h2>${store.storeName}</h2>
    <p class="popup-category">${store.category}</p>
    <p>${store.address}, ${store.city}, ${store.province} ${store.postalCode || ""}</p>
    <p><strong>Rating:</strong> ${store.rating ?? "N/A"} / 5</p>
    ${distance}
    <p><strong>Hours:</strong> ${store.openingHours || "Not available"}</p>
    <p><strong>Phone:</strong> ${store.phone || "Not available"}</p>
    <p><strong>Website:</strong> ${store.website || "Not available"}</p>
    <p><strong>Services:</strong> ${(store.servicesAvailable || []).join(", ")}</p>
  `;
  detailPanel.classList.remove("hidden");
}

closeDetailBtn.addEventListener("click", () => {
  detailPanel.classList.add("hidden");
});

async function loadAllStores() {
  const data = await StoreApi.getAllStores();
  populateCityOptions(data.stores);
  renderResults(data.stores);
}

async function handleSearch() {
  const query = searchInput.value.trim();

  if (!query) {
    await refreshFromFilters();
    return;
  }

  const data = await StoreApi.searchStores(query);
  renderResults(applyClientFilters(data.stores));
}

async function refreshFromFilters() {
  const category = categoryFilter.value;
  const city = cityFilter.value;
  const rating = ratingFilter.value;

  if (category || city || rating) {
    const data = await StoreApi.filterStores({ category, city, rating });
    renderResults(data.stores);
    return;
  }

  const data = await StoreApi.getAllStores();
  renderResults(data.stores);
}

async function handleFilterChange() {
  const query = searchInput.value.trim();
  if (query) {
    await handleSearch();
    return;
  }
  await refreshFromFilters();
}

async function handleLocateMe() {
  if (!navigator.geolocation) {
    alert("Geolocation is not supported by your browser.");
    return;
  }

  navigator.geolocation.getCurrentPosition(
    async (position) => {
      const { latitude, longitude } = position.coords;
      state.userLocation = { lat: latitude, lng: longitude };
      StoreMap.setUserLocation(latitude, longitude);

      const radius = radiusFilter.value;
      const data = await StoreApi.getNearbyStores({ lat: latitude, lng: longitude, radius });
      renderResults(applyClientFilters(data.stores));
    },
    () => {
      alert("Unable to retrieve your location. Please check your browser permissions.");
    }
  );
}

let searchDebounceTimer = null;
searchInput.addEventListener("input", () => {
  clearTimeout(searchDebounceTimer);
  searchDebounceTimer = setTimeout(handleSearch, 300);
});

categoryFilter.addEventListener("change", handleFilterChange);
cityFilter.addEventListener("change", handleFilterChange);
ratingFilter.addEventListener("change", handleFilterChange);
locateBtn.addEventListener("click", handleLocateMe);

populateCategoryOptions();
loadAllStores();
