
/*
====================================================
WinterShield AI - Frontend API Integration
====================================================

Responsibilities:
1. Search cities and towns.
2. Fetch live weather and winter risk data.
3. Check backend connectivity.
4. Retrieve assistance centres and inventory.
5. Submit and track assistance requests.
6. Communicate with the WinterShield AI Assistant.
7. Send environmental context to the AI Assistant.
====================================================
*/


// ============================================
// 1. API CONFIGURATION
// ============================================

const API_URL = "https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod";

const GEOCODING_URL =
    "https://geocoding-api.open-meteo.com/v1/search";


// ============================================
// 2. LOCATION SEARCH
// ============================================

// Search cities and towns.

export async function searchLocations(query) {

    const params = new URLSearchParams({
        name: query,
        count: "8",
        language: "en",
        format: "json"
    });

    const response = await fetch(
        `${GEOCODING_URL}?${params.toString()}`
    );

    if (!response.ok) {
        throw new Error("Location search service is unavailable.");
    }

    const data = await response.json();

    return data.results || [];

}


// ============================================
// 3. LIVE ENVIRONMENT AND RISK API
// ============================================

// Get live environmental and risk information.

export async function fetchLiveRisk(latitude, longitude) {

    const params = new URLSearchParams({
        latitude: String(latitude),
        longitude: String(longitude)
    });

    const response = await fetch(
        `${API_URL}/risk/live?${params.toString()}`
    );

    if (!response.ok) {
        throw new Error(`Backend error: ${response.status}`);
    }

    return await response.json();

}


// ============================================
// 4. BACKEND HEALTH CHECK
// ============================================

// Check backend connection.

export async function checkBackendHealth() {

    const response = await fetch(`${API_URL}/health`);

    if (!response.ok) {
        throw new Error("Backend is not responding.");
    }

    return await response.json();

}


// ============================================
// 5. WINTER HELP NETWORK API
// ============================================


// Get assistance centres.

export async function fetchCentres() {

    const response = await fetch(`${API_URL}/centres`);

    if (!response.ok) {
        throw new Error("Unable to load assistance centres.");
    }

    return await response.json();

}


// Get resource inventory.

export async function fetchInventory() {

    const response = await fetch(`${API_URL}/inventory`);

    if (!response.ok) {
        throw new Error("Unable to load resource inventory.");
    }

    return await response.json();

}


// Submit an assistance request.

export async function submitAssistanceRequest(requestData) {

    const response = await fetch(`${API_URL}/requests`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(requestData)

    });

    const data = await response.json();

    if (!response.ok) {

        throw new Error(
            data.detail || "Unable to submit assistance request."
        );

    }

    return data;

}


// Check assistance request status.

export async function fetchRequestStatus(requestId) {

    const response = await fetch(
        `${API_URL}/requests/${encodeURIComponent(requestId)}`
    );

    const data = await response.json();

    if (!response.ok) {

        throw new Error(
            data.detail || "Unable to find this request."
        );

    }

    return data;

}


// ============================================
// 6. WINTERSHIELD AI CHAT API
// ============================================

// Send a message, conversation history and
// optional environmental context to the AI Assistant.

export async function sendChatMessage(
    message,
    conversationHistory = [],
    environmentalContext = null
) {

    const response = await fetch(`${API_URL}/chat`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            message: message,

            conversation_history: conversationHistory,

            environmental_context: environmentalContext

        })

    });

    const data = await response.json();

    if (!response.ok) {

        throw new Error(
            data.detail || "Unable to contact WinterShield AI."
        );

    }

    return data;

}
