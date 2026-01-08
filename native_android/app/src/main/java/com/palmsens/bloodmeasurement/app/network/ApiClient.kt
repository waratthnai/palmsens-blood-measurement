package com.palmsens.bloodmeasurement.app.network

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

/**
 * Retrofit client for API communication
 */
object ApiClient {
    
    // Default to local network server
    // User can change this in settings
    private var baseUrl = "http://192.168.1.100:5000/"
    
    private val loggingInterceptor = HttpLoggingInterceptor().apply {
        level = HttpLoggingInterceptor.Level.BODY
    }
    
    private val okHttpClient = OkHttpClient.Builder()
        .addInterceptor(loggingInterceptor)
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .writeTimeout(30, TimeUnit.SECONDS)
        .build()
    
    private val retrofit: Retrofit by lazy {
        Retrofit.Builder()
            .baseUrl(baseUrl)
            .client(okHttpClient)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
    }
    
    val apiService: PalmSensApiService by lazy {
        retrofit.create(PalmSensApiService::class.java)
    }
    
    /**
     * Update base URL (e.g., from settings)
     */
    fun updateBaseUrl(url: String) {
        baseUrl = if (url.endsWith("/")) url else "$url/"
        // Note: Would need to recreate retrofit instance for this to take effect
    }
    
    /**
     * Get current base URL
     */
    fun getBaseUrl(): String = baseUrl
}
