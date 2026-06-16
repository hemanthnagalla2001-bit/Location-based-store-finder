// Thin wrapper around the backend REST API.

const API_BASE_URL = "http://127.0.0.1:5000/api";

async function requestJson(url) {
  const response = await fetch(url);
  const body = await response.json();
  if (!response.ok) {
    throw new Error(body.error || "Request failed");
  }
  return body;
}

const StoreApi = {
  getAllStores(limit = 1000) {
    return requestJson(`${API_BASE_URL}/stores?limit=${limit}`);
  },

  searchStores(query) {
    return requestJson(`${API_BASE_URL}/stores/search?query=${encodeURIComponent(query)}`);
  },

  filterStores({ category, city, rating } = {}) {
    const params = new URLSearchParams();
    if (category) params.set("category", category);
    if (city) params.set("city", city);
    if (rating) params.set("rating", rating);
    return requestJson(`${API_BASE_URL}/stores/filter?${params.toString()}`);
  },

  getNearbyStores({ lat, lng, radius }) {
    const params = new URLSearchParams({ lat, lng, radius });
    return requestJson(`${API_BASE_URL}/stores/nearby?${params.toString()}`);
  },

  getStoreById(id) {
    return requestJson(`${API_BASE_URL}/stores/${id}`);
  },
};
