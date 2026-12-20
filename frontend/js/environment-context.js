
/*
====================================================
WinterShield AI - Shared Environmental Context
====================================================

Stores the latest dashboard readings for the AI
Assistant to use when answering user questions.
====================================================
*/

let latestEnvironmentalContext = null;


// ============================================
// 1. SAVE DASHBOARD ENVIRONMENTAL DATA
// ============================================

export function updateEnvironmentalContext(data, currentLocation) {

    const environment = data?.environment || {};
    const risk = data?.risk_assessment || {};

    latestEnvironmentalContext = {

        location: [
            currentLocation?.name,
            currentLocation?.admin1,
            currentLocation?.country
        ].filter(Boolean).join(", ") || "Unknown",

        temperature: environment.temperature ?? null,

        visibility: environment.visibility ?? null,

        aqi: environment.aqi ?? null,

        wind_speed: environment.wind_speed ?? null,

        risk_level: risk.risk_level ?? null

    };

}


// ============================================
// 2. GET LATEST ENVIRONMENTAL CONTEXT
// ============================================

export function getEnvironmentalContext() {

    return latestEnvironmentalContext
        ? { ...latestEnvironmentalContext }
        : null;

}


// ============================================
// 3. CLEAR ENVIRONMENTAL CONTEXT
// ============================================

export function clearEnvironmentalContext() {

    latestEnvironmentalContext = null;

}
