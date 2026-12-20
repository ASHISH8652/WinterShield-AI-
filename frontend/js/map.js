// ============================================
// WinterShield AI - Map Module
// ============================================


// ============================================
// 1. MAP VARIABLES
// ============================================

let winterMap = null;

let selectedMarker = null;


// ============================================
// 2. VALIDATE LOCATION
// ============================================

function isValidLocation(location) {

    return (
        location &&
        Number.isFinite(Number(location.latitude)) &&
        Number.isFinite(Number(location.longitude)) &&
        Number(location.latitude) >= -90 &&
        Number(location.latitude) <= 90 &&
        Number(location.longitude) >= -180 &&
        Number(location.longitude) <= 180
    );

}


// ============================================
// 3. ESCAPE HTML CONTENT
// ============================================

function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, character => ({

        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"

    })[character]);

}


// ============================================
// 4. UPDATE MAP LOCATION STATUS
// ============================================

function updateMapStatus(location) {

    const status = document.getElementById(
        "mapLocationStatus"
    );

    if (status) {

        status.textContent =
            `Showing selected location: ${location.name || "Selected location"}`;

    }

}


// ============================================
// 5. INITIALIZE MAP
// ============================================

export function initializeMap(location) {

    const mapElement = document.getElementById(
        "winterMap"
    );


    // Check map element
    if (!mapElement) {

        console.error("Map element #winterMap was not found.");

        return;

    }


    // Check Leaflet availability
    if (typeof L === "undefined") {

        console.error(
            "Leaflet was not loaded. Check the CDN scripts."
        );

        return;

    }


    // Validate coordinates
    if (!isValidLocation(location)) {

        console.error("Invalid location coordinates.");

        return;

    }


    // Remove existing map if necessary
    if (winterMap) {

        winterMap.remove();

        winterMap = null;

        selectedMarker = null;

    }


    // Create map
    winterMap = L.map(mapElement).setView(

        [
            Number(location.latitude),
            Number(location.longitude)
        ],

        12

    );


    // Add OpenStreetMap tiles
    L.tileLayer(

        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",

        {

            attribution: "&copy; OpenStreetMap contributors",

            maxZoom: 19

        }

    )
    .on("tileerror", error => {

        console.error(
            "Map tile loading error:",
            error
        );

    })
    .addTo(winterMap);


    // Add location marker
    selectedMarker = L.marker([

        Number(location.latitude),
        Number(location.longitude)

    ]).addTo(winterMap);


    // Add marker popup
    selectedMarker.bindPopup(

        `<strong>${escapeHTML(location.name || "Selected location")}</strong><br>Selected location`

    );


    selectedMarker.openPopup();


    // Update location status
    updateMapStatus(location);


    // Fix map sizing
    requestAnimationFrame(() => {

        winterMap.invalidateSize();

    });

}


// ============================================
// 6. UPDATE SELECTED LOCATION
// ============================================

export function updateMap(location) {

    // Check map initialization
    if (!winterMap || !selectedMarker) {

        console.warn("Map is not initialized yet.");

        return;

    }


    // Validate coordinates
    if (!isValidLocation(location)) {

        console.error("Invalid location coordinates.");

        return;

    }


    const coordinates = [

        Number(location.latitude),

        Number(location.longitude)

    ];


    // Move map to selected location
    winterMap.setView(

        coordinates,

        12

    );


    // Move marker
    selectedMarker.setLatLng(coordinates);


    // Update popup
    selectedMarker.setPopupContent(

        `<strong>${escapeHTML(location.name || "Selected location")}</strong><br>Selected location`

    );


    selectedMarker.openPopup();


    // Update location status
    updateMapStatus(location);


    // Fix map sizing
    requestAnimationFrame(() => {

        winterMap.invalidateSize();

    });

}