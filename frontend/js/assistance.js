/*
====================================================
WinterShield AI - Winter Help Network
====================================================

Responsibilities:
1. Display assistance centres.
2. Display available demonstration inventory.
3. Load assistance data from the backend.
4. Submit assistance requests.
5. Generate and display request IDs.
6. Track submitted assistance requests.
7. Display request details and status.
8. Handle loading and API errors.
9. Prevent duplicate request submissions.
10. Validate user input.

IMPORTANT:
All current centre, inventory and request records
are demonstration records.

No real-world assistance is guaranteed.

====================================================
*/


import {
    fetchCentres,
    fetchInventory,
    submitAssistanceRequest,
    fetchRequestStatus
} from "./api.js";


// ============================================
// 1. HTML ELEMENTS
// ============================================

const centresContainer =
    document.getElementById("centresContainer");

const inventoryContainer =
    document.getElementById("inventoryContainer");

const assistanceForm =
    document.getElementById("assistanceForm");

const submitRequestBtn =
    document.getElementById("submitRequestBtn");

const requestMessage =
    document.getElementById("requestMessage");

const requestIdInput =
    document.getElementById("requestIdInput");

const checkRequestBtn =
    document.getElementById("checkRequestBtn");

const requestStatusResult =
    document.getElementById("requestStatusResult");


// ============================================
// 2. SUBMISSION STATE
// ============================================

// Prevent duplicate assistance submissions.

let isSubmittingRequest = false;

let isCheckingRequest = false;


// ============================================
// 3. DISPLAY ASSISTANCE CENTRES
// ============================================

function displayCentres(centres) {

    if (!centresContainer) return;

    centresContainer.replaceChildren();

    if (!Array.isArray(centres) || centres.length === 0) {

        centresContainer.textContent =
            "No demonstration centres available.";

        return;

    }

    centres.forEach((centre) => {

        const card = document.createElement("article");

        card.className = "assistance-card";


        const title = document.createElement("h4");

        title.textContent =
            centre.name || "Unnamed demonstration centre";


        const location = document.createElement("p");

        location.textContent =
            `📍 ${centre.location || "Location unavailable"}`;


        const description = document.createElement("p");

        description.textContent =
            centre.description || "No description available.";


        const notice = document.createElement("span");

        notice.className = "demo-label";

        notice.textContent = "DEMO RECORD";


        card.append(
            title,
            location,
            description,
            notice
        );

        centresContainer.appendChild(card);

    });

}


// ============================================
// 4. DISPLAY RESOURCE INVENTORY
// ============================================

function displayInventory(inventory) {

    if (!inventoryContainer) return;

    inventoryContainer.replaceChildren();

    if (!Array.isArray(inventory) || inventory.length === 0) {

        inventoryContainer.textContent =
            "No demonstration inventory available.";

        return;

    }

    inventory.forEach((item) => {

        const card = document.createElement("article");

        card.className = "assistance-card";


        const title = document.createElement("h4");

        title.textContent =
            item.resource || "Unknown resource";


        const quantity = document.createElement("p");

        quantity.textContent =
            `Example quantity: ${item.quantity ?? "--"} ${item.unit || ""}`;


        const centre = document.createElement("p");

        centre.textContent =
            `Centre ID: ${item.centre_id || "Unavailable"}`;


        const notice = document.createElement("span");

        notice.className = "demo-label";

        notice.textContent = "SAMPLE INVENTORY";


        card.append(
            title,
            quantity,
            centre,
            notice
        );

        inventoryContainer.appendChild(card);

    });

}


// ============================================
// 5. LOAD ASSISTANCE DATA
// ============================================

async function loadAssistanceData() {

    if (centresContainer) {

        centresContainer.textContent =
            "Loading assistance centres...";

    }

    if (inventoryContainer) {

        inventoryContainer.textContent =
            "Loading resource inventory...";

    }

    try {

        const [centreData, inventoryData] =
            await Promise.all([

                fetchCentres(),

                fetchInventory()

            ]);


        displayCentres(
            centreData.centres || []
        );


        displayInventory(
            inventoryData.inventory || []
        );


    } catch (error) {

        console.error(
            "Assistance loading error:",
            error
        );


        if (centresContainer) {

            centresContainer.textContent =
                "Unable to load assistance centres. Please retry.";

        }


        if (inventoryContainer) {

            inventoryContainer.textContent =
                "Unable to load resource inventory. Please retry.";

        }

    }

}


// ============================================
// 6. SUBMIT ASSISTANCE REQUEST
// ============================================

if (assistanceForm) {

    assistanceForm.addEventListener("submit", async (event) => {

        event.preventDefault();


        // Prevent duplicate submissions

        if (isSubmittingRequest) return;

        if (!submitRequestBtn) return;


        isSubmittingRequest = true;

        submitRequestBtn.disabled = true;

        submitRequestBtn.textContent = "Submitting...";


        if (requestMessage) {

            requestMessage.textContent = "";

            requestMessage.className = "request-message";

        }


        // ====================================
        // COLLECT FORM DATA
        // ====================================

        const requestResource =
            document.getElementById("requestResource");

        const requestQuantity =
            document.getElementById("requestQuantity");

        const requestLocation =
            document.getElementById("requestLocation");

        const requestDescription =
            document.getElementById("requestDescription");


        const requestData = {

            resource: requestResource?.value || "",

            quantity: Number(requestQuantity?.value),

            location: requestLocation?.value.trim() || "",

            description: requestDescription?.value.trim() || ""

        };


        // ====================================
        // FRONTEND VALIDATION
        // ====================================

        if (
            !requestData.resource ||
            !Number.isInteger(requestData.quantity) ||
            requestData.quantity < 1 ||
            requestData.quantity > 100 ||
            !requestData.location ||
            requestData.location.length > 200 ||
            requestData.description.length > 500
        ) {

            if (requestMessage) {

                requestMessage.classList.add("request-error");

                requestMessage.textContent =
                    "Please enter valid request details. Quantity must be between 1 and 100.";

            }


            isSubmittingRequest = false;

            submitRequestBtn.disabled = false;

            submitRequestBtn.textContent =
                "Submit Demo Request";

            return;

        }


        // ====================================
        // SEND REQUEST TO BACKEND
        // ====================================

        try {

            const result =
                await submitAssistanceRequest(requestData);


            const request = result?.request;


            if (!request || !request.request_id) {

                throw new Error(
                    "The server did not return a valid request ID."
                );

            }


            // Display success message

            if (requestMessage) {

                requestMessage.classList.add(
                    "request-success"
                );

                requestMessage.textContent =
                    `Demo request received successfully. ` +
                    `Request ID: ${request.request_id}. ` +
                    "No real assistance has been arranged.";

            }


            // Automatically fill tracking field

            if (requestIdInput) {

                requestIdInput.value =
                    request.request_id;

            }


            // Clear form after successful submission

            assistanceForm.reset();


        } catch (error) {

            console.error(
                "Request submission error:",
                error
            );


            if (requestMessage) {

                requestMessage.classList.add(
                    "request-error"
                );

                requestMessage.textContent =
                    error.message ||
                    "Unable to submit your request. Please try again.";

            }

        } finally {

            isSubmittingRequest = false;

            submitRequestBtn.disabled = false;

            submitRequestBtn.textContent =
                "Submit Demo Request";

        }

    });

}


// ============================================
// 7. FORMAT REQUEST DATE
// ============================================

function formatRequestDate(dateValue) {

    if (!dateValue) {

        return "Unavailable";

    }

    const date = new Date(dateValue);


    if (Number.isNaN(date.getTime())) {

        return "Unavailable";

    }


    return date.toLocaleString("en-IN", {

        dateStyle: "medium",

        timeStyle: "short"

    });

}


// ============================================
// 8. DISPLAY REQUEST DETAILS
// ============================================

function displayRequestDetails(request) {

    if (!requestStatusResult) return;

    requestStatusResult.replaceChildren();


    const details = [

        ["Request ID", request.request_id],

        ["Resource", request.resource],

        ["Quantity", request.quantity],

        ["Location", request.location],

        ["Description", request.description || "Not provided"],

        ["Status", request.status],

        ["Submitted", formatRequestDate(request.created_at)]

    ];


    const heading = document.createElement("h4");

    heading.textContent = "Request Details";

    requestStatusResult.appendChild(heading);


    details.forEach(([label, value]) => {

        const paragraph = document.createElement("p");

        const strong = document.createElement("strong");

        strong.textContent = `${label}: `;


        const span = document.createElement("span");

        span.textContent =
            value !== undefined && value !== null
                ? String(value)
                : "Unavailable";


        paragraph.append(
            strong,
            span
        );

        requestStatusResult.appendChild(paragraph);

    });


    // Demonstration notice

    const notice = document.createElement("p");

    notice.className = "demo-label";

    notice.textContent =
        "DEMONSTRATION REQUEST — No real assistance has been arranged.";

    requestStatusResult.appendChild(notice);

}


// ============================================
// 9. CHECK REQUEST STATUS
// ============================================

if (checkRequestBtn) {

    checkRequestBtn.addEventListener("click", async () => {


        // Prevent repeated tracking requests

        if (isCheckingRequest) return;

        if (!requestStatusResult) return;


        const requestId =
            requestIdInput?.value.trim() || "";


        requestStatusResult.replaceChildren();

        requestStatusResult.className =
            "request-message";


        // Validate request ID

        if (!requestId) {

            requestStatusResult.classList.add(
                "request-error"
            );

            requestStatusResult.textContent =
                "Please enter a request ID.";

            return;

        }


        isCheckingRequest = true;

        checkRequestBtn.disabled = true;

        checkRequestBtn.textContent = "Checking...";


        try {

            const request =
                await fetchRequestStatus(requestId);


            if (!request || !request.request_id) {

                throw new Error(
                    "Invalid request information received."
                );

            }


            requestStatusResult.classList.add(
                "request-success"
            );


            displayRequestDetails(request);


        } catch (error) {

            console.error(
                "Request tracking error:",
                error
            );


            requestStatusResult.classList.add(
                "request-error"
            );

            requestStatusResult.textContent =
                error.message ||
                "Unable to retrieve request status.";


        } finally {

            isCheckingRequest = false;

            checkRequestBtn.disabled = false;

            checkRequestBtn.textContent =
                "Check Status";

        }

    });

}


// ============================================
// 10. INITIALIZE WINTER HELP NETWORK
// ============================================

loadAssistanceData();


console.log(
    "WinterShield AI Winter Help Network initialized."
);