package com.palmsens.bloodmeasurement.app.data

/**
 * USB Device information
 */
data class UsbDeviceInfo(
    val deviceName: String,
    val vendorId: Int,
    val productId: Int,
    val serialNumber: String?,
    val manufacturer: String?,
    val product: String?
) {
    val name: String
        get() = product ?: manufacturer ?: "Unknown Device"
    
    val displayName: String
        get() = product ?: manufacturer ?: "Unknown Device (VID:$vendorId PID:$productId)"
    
    val isPalmSens: Boolean
        get() = manufacturer?.contains("PalmSens", ignoreCase = true) == true ||
                product?.contains("PalmSens", ignoreCase = true) == true ||
                product?.contains("Sensit", ignoreCase = true) == true ||
                product?.contains("Smart", ignoreCase = true) == true
}

/**
 * Connection state sealed class
 */
sealed class ConnectionState {
    object Disconnected : ConnectionState()
    object Connecting : ConnectionState()
    data class Connected(val deviceInfo: UsbDeviceInfo) : ConnectionState()
    data class Error(val message: String) : ConnectionState()
}
