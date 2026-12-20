
/*
====================================================
WinterShield AI - Frontend Chat Assistant
====================================================

Responsibilities:
1. Handle user chat messages.
2. Communicate with the FastAPI backend.
3. Display AI-generated responses.
4. Show loading and error messages.
5. Prevent empty or repeated submissions.
6. Maintain conversation history.
7. Send live environmental context.
8. Display AI response source and status.

====================================================
*/

import { sendChatMessage } from "./api.js";

import {
    getEnvironmentalContext
} from "./environment-context.js";


// ============================================
// 1. GET HTML ELEMENTS
// ============================================

const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");
const chatSendBtn = document.getElementById("chatSendBtn");
const chatStatus = document.getElementById("chatStatus");


// ============================================
// 2. CONVERSATION MEMORY
// ============================================

// Stores conversation while the page remains open.
// Maximum 10 messages (5 user-assistant exchanges).

let conversationHistory = [];


// ============================================
// 3. CHECK REQUIRED ELEMENTS
// ============================================

if (
    !chatForm ||
    !chatInput ||
    !chatMessages ||
    !chatSendBtn ||
    !chatStatus
) {

    console.error(
        "WinterShield AI Assistant: Required HTML elements not found."
    );

} else {

    initializeAssistant();

}


// ============================================
// 4. INITIALIZE ASSISTANT
// ============================================

function initializeAssistant() {

    chatForm.addEventListener(
        "submit",
        handleChatSubmit
    );

    console.log(
        "WinterShield AI Assistant initialized successfully."
    );

}


// ============================================
// 5. HANDLE CHAT FORM SUBMISSION
// ============================================

async function handleChatSubmit(event) {

    event.preventDefault();

    const message = chatInput.value.trim();


    // ========================================
    // VALIDATE USER MESSAGE
    // ========================================

    if (!message) {

        chatStatus.textContent =
            "Please enter a message.";

        return;

    }

    if (message.length > 2000) {

        chatStatus.textContent =
            "Your message must not exceed 2000 characters.";

        return;

    }


    // ========================================
    // DISPLAY USER MESSAGE
    // ========================================

    addChatMessage(
        "You",
        message,
        "user-message"
    );

    chatInput.value = "";


    // ========================================
    // PREVENT REPEATED SUBMISSIONS
    // ========================================

    chatInput.disabled = true;
    chatSendBtn.disabled = true;
    chatSendBtn.textContent = "Sending...";

    chatStatus.textContent =
        "WinterShield AI is thinking...";


    try {


        // ====================================
        // GET LATEST ENVIRONMENTAL CONTEXT
        // ====================================

        const environmentalContext =
            getEnvironmentalContext();


        // ====================================
        // SEND MESSAGE TO BACKEND
        // ====================================

        const result = await sendChatMessage(
            message,
            conversationHistory,
            environmentalContext
        );


        // ====================================
        // VALIDATE RESPONSE
        // ====================================

        if (
            !result ||
            !result.success ||
            !result.response
        ) {

            throw new Error(
                "The assistant returned an invalid response."
            );

        }


        // ====================================
        // SAVE CONVERSATION HISTORY
        // ====================================

        conversationHistory.push(

            {
                role: "user",
                content: message
            },

            {
                role: "assistant",
                content: result.response
            }

        );

        // Keep only the latest 10 messages.
        conversationHistory =
            conversationHistory.slice(-10);


        // ====================================
        // DISPLAY AI RESPONSE
        // ====================================

        addChatMessage(
            "❄️ WinterShield AI",
            result.response,
            "assistant-message"
        );


        // ====================================
        // DISPLAY RESPONSE SOURCE
        // ====================================

        if (result.mode === "LOCAL_FALLBACK") {

            chatStatus.textContent =
                "⚠️ Local safety assistant is active. " +
                "Amazon Bedrock is temporarily unavailable.";

        } else if (result.mode === "AMAZON_BEDROCK") {

            chatStatus.textContent =
                "✓ Connected to Amazon Bedrock.";

        } else {

            chatStatus.textContent = "";

        }


        // ====================================
        // SHOW CONTEXT AVAILABILITY
        // ====================================

        if (!environmentalContext) {

            chatStatus.textContent +=
                " Dashboard environmental data is not available yet.";

        }

    } catch (error) {

        console.error(
            "WinterShield AI Chat Error:",
            error
        );

        chatStatus.textContent =
            error.message ||
            "Unable to connect to WinterShield AI. Please try again.";

        // Failed messages are not added to conversation memory.

    } finally {


        // ====================================
        // RESTORE CHAT CONTROLS
        // ====================================

        chatInput.disabled = false;
        chatSendBtn.disabled = false;
        chatSendBtn.textContent = "Send";

        chatInput.focus();

    }

}


// ============================================
// 6. DISPLAY CHAT MESSAGE
// ============================================

function addChatMessage(
    sender,
    message,
    messageClass
) {

    const messageContainer =
        document.createElement("div");

    messageContainer.className =
        `chat-message ${messageClass}`;


    const senderElement =
        document.createElement("strong");

    senderElement.textContent = sender;


    const messageElement =
        document.createElement("p");

    messageElement.textContent = message;


    messageContainer.appendChild(senderElement);

    messageContainer.appendChild(messageElement);

    chatMessages.appendChild(messageContainer);


    // Scroll to the latest message.

    chatMessages.scrollTop =
        chatMessages.scrollHeight;

}
