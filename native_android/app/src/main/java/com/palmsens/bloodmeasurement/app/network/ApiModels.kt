package com.palmsens.bloodmeasurement.app.network

/**
 * Data models for API
 */
data class MeasurementUploadRequest(
    val timestamp: Long,
    val technique: String,
    val deviceName: String,
    val deviceSerialNumber: String?,
    val parameters: Map<String, Any>,
    val dataPoints: List<DataPointDto>
)

data class DataPointDto(
    val voltage: Double,
    val current: Double,
    val time: Double
)

data class MeasurementUploadResponse(
    val success: Boolean,
    val message: String,
    val measurementId: String?
)

data class ServerStatusResponse(
    val status: String,
    val version: String,
    val timestamp: Long
)
