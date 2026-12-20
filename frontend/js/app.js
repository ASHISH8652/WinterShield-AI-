// ============================================
// WinterShield AI - Main Application
// ============================================


// Import API functions
import {
    fetchLiveRisk,
    searchLocations
} from "./api.js";

import "./assistance.js";


// Import dashboard functions
import {
    displayData,
    displayError
} from "./dashboard.js";


// Import GPS location function
import {
    getUserLocation
} from "./location.js";


// Import map functions
import {
    initializeMap,
    updateMap
} from "./map.js";


// ============================================
// 1. DEFAULT LOCATION
// ============================================

const defaultLocation = {
    latitude: 20.2961,
    longitude: 85.8245,
    name: "Bhubaneswar",
    admin1: "Odisha",
    country: "India"
};


// Currently selected location
let currentLocation = defaultLocation;


// ============================================
// 2. HTML ELEMENT REFERENCES
// ============================================

const refreshBtn = document.getElementById("refreshBtn");

const locationBtn = document.getElementById("locationBtn");

const searchBtn = document.getElementById("searchLocationBtn");

const searchInput = document.getElementById("locationSearch");

const resultsContainer = document.getElementById("locationResults");

const searchMessage = document.getElementById("searchMessage");


// ============================================
// 3. SEARCH STATUS MESSAGE
// ============================================

function showSearchMessage(message) {

    if (searchMessage) {

        searchMessage.textContent = message;

    }

}


// ============================================
// 4. LOAD ENVIRONMENTAL AND RISK DATA
// ============================================

async function loadRiskData() {

    if (refreshBtn) {

        refreshBtn.disabled = true;

        refreshBtn.textContent = "Loading...";

    }

    let success = false;

    try {

        // Request data from FastAPI backend
        const data = await fetchLiveRisk(
            currentLocation.latitude,
            currentLocation.longitude
        );


        // Update dashboard
        displayData(data, currentLocation);


        console.log("WinterShield AI data:", data);

        success = true;


    } catch (error) {

        console.error("Dashboard error:", error);

        displayError(error.message);


    } finally {

        if (refreshBtn) {

            refreshBtn.disabled = false;

            refreshBtn.textContent = "↻ Refresh Data";

        }

    }

    return success;

}


// ============================================
// 5. DISPLAY LOCATION SEARCH RESULTS
// ============================================

function displaySearchResults(locations) {

    // Clear previous results
    resultsContainer.replaceChildren();


    // Check whether results exist
    if (locations.length === 0) {

        showSearchMessage("No matching locations found.");

        return;

    }


    showSearchMessage(
        `${locations.length} locations found. Select one to continue.`
    );


    // Create a button for every location
    locations.forEach((place) => {

        const button = document.createElement("button");

        button.type = "button";

        button.className = "location-result";


        // Display location details
        const details = [
            place.name,
            place.admin1,
            place.country
        ].filter(Boolean);


        button.textContent = details.join(", ");


        // Select location when clicked
        button.addEventListener("click", () => {

            selectLocation(place);

        });


        resultsContainer.appendChild(button);

    });

}


// ============================================
// 6. SEARCH FOR A CITY OR TOWN
// ============================================

async function handleLocationSearch() {

    const query = searchInput.value.trim();


    // Validate search input
    if (query.length < 2) {

        resultsContainer.replaceChildren();

        showSearchMessage("Enter at least 2 characters.");

        return;

    }


    searchBtn.disabled = true;

    searchBtn.textContent = "Searching...";


    resultsContainer.replaceChildren();

    showSearchMessage("Searching locations...");


    try {

        // Search using Open-Meteo Geocoding API
        const locations = await searchLocations(query);


        // Display search results
        displaySearchResults(locations);


    } catch (error) {

        console.error("Search error:", error);

        showSearchMessage(
            "Unable to search locations. Check your internet connection and try again."
        );


    } finally {

        searchBtn.disabled = false;

        searchBtn.textContent = "Search";

    }

}


// ============================================
// 7. SELECT A SEARCHED LOCATION
// ============================================

async function selectLocation(place) {

    // Update selected location
    currentLocation = {

        latitude: place.latitude,

        longitude: place.longitude,

        name: place.name,

        admin1: place.admin1 || "",

        country: place.country || ""

    };


    // Update map marker and map position
    updateMap(currentLocation);


    // Update search input
    searchInput.value = [
        place.name,
        place.admin1,
        place.country
    ].filter(Boolean).join(", ");


    // Clear previous search results
    resultsContainer.replaceChildren();


    showSearchMessage(
        "Location selected. Loading environmental data..."
    );


    // Load data for selected location
    const success = await loadRiskData();


    showSearchMessage(
        success
            ? "Environmental data updated for selected location."
            : "Unable to update environmental data. Please try again."
    );

}


// ============================================
// 8. USE CURRENT GPS LOCATION
// ============================================

async function useMyLocation() {

    locationBtn.disabled = true;

    locationBtn.textContent = "Getting Location...";


    try {

        // Request browser GPS location
        const position = await getUserLocation();


        // Update current location
        currentLocation = {

            latitude: position.latitude,

            longitude: position.longitude,

            name: "Your Current Location",

            admin1: "",

            country: ""

        };


        // Update map
        updateMap(currentLocation);


        // Clear search input and results
        searchInput.value = "";

        resultsContainer.replaceChildren();


        showSearchMessage(
            "Using your current GPS location."
        );


        // Load environmental data
        const success = await loadRiskData();

        if (!success) {

            showSearchMessage(
                "Location detected, but environmental data could not be loaded."
            );

        }


    } catch (error) {

        console.error("GPS error:", error);


        alert(
            "Unable to access your location. Please allow browser location permission and try again."
        );


    } finally {

        locationBtn.disabled = false;

        locationBtn.textContent = "Use My Location";

    }

}


// ============================================
// 9. EVENT LISTENERS
// ============================================


// Search button
searchBtn.addEventListener(
    "click",
    handleLocationSearch
);


// Press Enter to search
searchInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter") {

        event.preventDefault();

        handleLocationSearch();

    }

});


// Refresh environmental data
refreshBtn.addEventListener(
    "click",
    loadRiskData
);


// Use current GPS location
locationBtn.addEventListener(
    "click",
    useMyLocation
);


// ============================================
// 10. INITIALIZE APPLICATION
// ============================================


// Initialize map with default location
initializeMap(currentLocation);


// Load initial dashboard data
loadRiskData();


console.log("WinterShield AI application initialized.");