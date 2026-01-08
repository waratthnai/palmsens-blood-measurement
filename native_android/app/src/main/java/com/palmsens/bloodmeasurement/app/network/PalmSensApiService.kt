package com.palmsens.bloodmeasurement.app.network

import retrofit2.Response
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST

/**
 * Retrofit API Service
 */
interface PalmSensApiService {
    
    @GET("/api/status")
    suspend fun getServerStatus(): Response<ServerStatusResponse>
    
    @POST("/api/measurements")
    suspend fun uploadMeasurement(
        @Body request: MeasurementUploadRequest
    ): Response<MeasurementUploadResponse>
}
