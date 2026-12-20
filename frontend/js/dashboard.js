
/*
====================================================
WinterShield AI - Dashboard Display Module
====================================================

Responsibilities:
1. Display selected location.
2. Display environmental metrics.
3. Display winter risk assessment.
4. Display risk reasons and precautions.
5. Display environmental data update times.
6. Apply risk-level styling.
7. Handle unavailable environmental data.
8. Share dashboard readings with the AI Assistant.

====================================================
*/

import {
    updateEnvironmentalContext,
    clearEnvironmentalContext
} from "./environment-context.js";


// ============================================
// 1. UPDATE TEXT CONTENT
// ============================================

function setText(id, value) {

    const element = document.getElementById(id);

    if (element) {
        element.textContent = value;
    }

}


// ============================================
// 2. RENDER LIST ITEMS SAFELY
// ============================================

function renderList(id, items) {

    const element = document.getElementById(id);

    if (!element) return;

    element.replaceChildren();

    const values = Array.isArray(items) ? items : [];

    values.forEach((item) => {

        const li = document.createElement("li");

        li.textContent = String(item);

        element.appendChild(li);

    });

    if (values.length === 0) {

        const li = document.createElement("li");

        li.textContent = "No information available.";

        element.appendChild(li);

    }

}


// ============================================
// 3. FORMAT ENVIRONMENTAL VALUES
// ============================================

function formatMetric(value, unit, decimalPlaces = 1) {

    if (
        value === null ||
        value === undefined ||
        !Number.isFinite(Number(value))
    ) {
        return "--";
    }

    return `${Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: decimalPlaces
    })} ${unit}`;

}


// ============================================
// 4. APPLY RISK-LEVEL STYLING
// ============================================

function applyRiskStyling(level) {

    const riskPanel = document.querySelector(".risk-panel");

    if (!riskPanel) return;

    riskPanel.classList.remove(
        "risk-low",
        "risk-moderate",
        "risk-high",
        "risk-unavailable"
    );

    const normalizedLevel = String(level || "").toLowerCase();

    if (
        ["low", "moderate", "high"].includes(normalizedLevel)
    ) {

        riskPanel.classList.add(`risk-${normalizedLevel}`);

    } else {

        riskPanel.classList.add("risk-unavailable");

    }

}


// ============================================
// 5. DISPLAY ENVIRONMENTAL DASHBOARD DATA
// ============================================

export function displayData(data, currentLocation) {

    // Safely read backend response.
    const environment = data?.environment || {};
    const risk = data?.risk_assessment || {};


    // ========================================
    // SHARE DATA WITH AI ASSISTANT
    // ========================================

    updateEnvironmentalContext(
        data,
        currentLocation
    );


    // ========================================
    // SELECTED LOCATION
    // ========================================

    const locationParts = [
        currentLocation?.name,
        currentLocation?.admin1,
        currentLocation?.country
    ].filter(Boolean);

    setText(
        "locationName",
        locationParts.length > 0
            ? locationParts.join(", ")
            : "Selected location"
    );


    // ========================================
    // ENVIRONMENTAL METRICS
    // ========================================

    setText(
        "temperature",
        formatMetric(environment.temperature, "°C")
    );

    setText(
        "visibility",
        formatMetric(environment.visibility, "m", 0)
    );

    setText(
        "aqi",
        environment.aqi != null &&
        Number.isFinite(Number(environment.aqi))
            ? Math.round(Number(environment.aqi))
            : "--"
    );

    setText(
        "windSpeed",
        formatMetric(environment.wind_speed, "km/h")
    );


    // ========================================
    // WINTER RISK ASSESSMENT
    // ========================================

    const riskLevel = risk.risk_level || "Unavailable";

    setText(
        "riskLevel",
        riskLevel
    );

    setText(
        "riskScore",
        risk.risk_score != null
            ? `Prototype risk score: ${risk.risk_score}`
            : "Risk score unavailable"
    );

    setText(
        "riskMessage",
        risk.risk_level
            ? "Assessment based on available environmental indicators. This is a prototype assessment, not an official government warning."
            : "Risk assessment could not be calculated."
    );


    // ========================================
    // RISK REASONS
    // ========================================

    renderList(
        "riskReasons",
        risk.reasons
    );


    // ========================================
    // SAFETY PRECAUTIONS
    // ========================================

    renderList(
        "precautions",
        risk.precautions
    );


    // ========================================
    // DATA UPDATE TIME AND SOURCE
    // ========================================

    const weatherTime =
        environment.weather_time || "Unavailable";

    const airTime =
        environment.air_quality_time || "Unavailable";

    setText(
        "lastUpdated",
        `Weather data: ${weatherTime} | Air quality data: ${airTime} | Source: Open-Meteo. Visibility is a model-based estimate.`
    );


    // ========================================
    // APPLY RISK STYLING
    // ========================================

    applyRiskStyling(riskLevel);

}


// ============================================
// 6. HANDLE DASHBOARD ERRORS
// ============================================

export function displayError(message) {

    const errorMessage =
        message || "Unable to retrieve environmental data.";


    // ========================================
    // CLEAR OLD ENVIRONMENTAL READINGS
    // ========================================

    clearEnvironmentalContext();

    setText("temperature", "--");
    setText("visibility", "--");
    setText("aqi", "--");
    setText("windSpeed", "--");


    // ========================================
    // UPDATE RISK INFORMATION
    // ========================================

    setText(
        "riskLevel",
        "Unavailable"
    );

    setText(
        "riskScore",
        "Risk score: --"
    );

    setText(
        "riskMessage",
        errorMessage
    );


    // ========================================
    // UPDATE REASONS AND PRECAUTIONS
    // ========================================

    renderList(
        "riskReasons",
        [errorMessage]
    );

    renderList(
        "precautions",
        [
            "Please retry when environmental data is available.",
            "Check official weather and air quality advisories before travelling."
        ]
    );


    // ========================================
    // UPDATE DATA STATUS
    // ========================================

    setText(
        "lastUpdated",
        "Environmental data currently unavailable."
    );


    // ========================================
    // APPLY UNAVAILABLE STYLING
    // ========================================

    applyRiskStyling("unavailable");

}
