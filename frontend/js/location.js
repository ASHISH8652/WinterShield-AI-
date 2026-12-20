// ============================================
// WinterShield AI - GPS Location Module
// ============================================


// ============================================
// 1. GET USER'S CURRENT LOCATION
// ============================================

export function getUserLocation() {

    return new Promise((resolve, reject) => {


        // Check browser GPS support
        if (!navigator.geolocation) {

            reject(
                new Error(
                    "Geolocation is not supported by this browser."
                )
            );

            return;

        }


        // Request current location
        navigator.geolocation.getCurrentPosition(

            // ====================================
            // SUCCESS CALLBACK
            // ====================================

            position => {

                const latitude =
                    position.coords.latitude;

                const longitude =
                    position.coords.longitude;


                // Validate coordinates
                if (
                    !Number.isFinite(latitude) ||
                    !Number.isFinite(longitude)
                ) {

                    reject(
                        new Error(
                            "Invalid GPS coordinates received."
                        )
                    );

                    return;

                }


                resolve({

                    latitude: latitude,

                    longitude: longitude,

                    name: "Your Current Location"

                });

            },


            // ====================================
            // ERROR CALLBACK
            // ====================================

            error => {

                let message =
                    "Unable to retrieve your location.";


                switch (error.code) {

                    case error.PERMISSION_DENIED:

                        message =
                            "Location permission was denied. Please allow location access in your browser.";

                        break;


                    case error.POSITION_UNAVAILABLE:

                        message =
                            "Your current location is unavailable. Please check your device GPS settings.";

                        break;


                    case error.TIMEOUT:

                        message =
                            "Location request timed out. Please try again.";

                        break;

                }


                reject(
                    new Error(message)
                );

            },


            // ====================================
            // LOCATION OPTIONS
            // ====================================

            {

                enableHighAccuracy: false,

                timeout: 15000,

                maximumAge: 60000

            }

        );

    });

}