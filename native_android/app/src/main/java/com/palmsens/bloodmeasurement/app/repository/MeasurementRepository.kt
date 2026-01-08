package com.palmsens.bloodmeasurement.app.repository

import android.content.Context
import android.util.Log
import com.google.gson.Gson
import com.palmsens.bloodmeasurement.app.data.MeasurementResult
import com.palmsens.bloodmeasurement.app.database.AppDatabase
import com.palmsens.bloodmeasurement.app.database.DataPoint
import com.palmsens.bloodmeasurement.app.database.MeasurementEntity
import com.palmsens.bloodmeasurement.app.network.ApiClient
import com.palmsens.bloodmeasurement.app.network.DataPointDto
import com.palmsens.bloodmeasurement.app.network.MeasurementUploadRequest
import com.palmsens.bloodmeasurement.app.network.NetworkMonitor
import com.palmsens.bloodmeasurement.app.sync.SyncManager
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first

/**
 * Repository for handling measurement data storage and sync
 */
class MeasurementRepository(context: Context) {
    
    private val database = AppDatabase.getDatabase(context)
    private val measurementDao = database.measurementDao()
    private val networkMonitor = NetworkMonitor(context)
    private val syncManager = SyncManager(context)
    private val gson = Gson()
    
    init {
        // Schedule periodic sync on initialization
        syncManager.schedulePeriodicSync()
    }
    
    /**
     * Save measurement data
     * - If online: save to local DB and upload immediately
     * - If offline: save to local DB for later sync
     */
    suspend fun saveMeasurement(
        result: MeasurementResult,
        deviceName: String,
        deviceSerialNumber: String?
    ): Result<Long> {
        return try {
            // Create entity
            val entity = MeasurementEntity(
                timestamp = result.startTime,
                technique = result.technique.name,
                deviceName = deviceName,
                deviceSerialNumber = deviceSerialNumber,
                parameters = gson.toJson(result.parameters),
                dataPoints = result.dataPoints.map { dp ->
                    com.palmsens.bloodmeasurement.app.database.DataPoint(
                        voltage = dp.potential,
                        current = dp.current,
                        time = dp.time
                    )
                },
                isSynced = false
            )
            
            // Save to local database
            val id = measurementDao.insert(entity)
            Log.d(TAG, "Measurement saved to local DB with ID: $id")
            
            // Try to upload immediately if network available
            if (networkMonitor.isNetworkAvailable()) {
                Log.d(TAG, "Network available, attempting immediate upload...")
                uploadMeasurement(entity.copy(id = id))
            } else {
                Log.d(TAG, "Network unavailable, measurement queued for later sync")
            }
            
            Result.success(id)
            
        } catch (e: Exception) {
            Log.e(TAG, "Error saving measurement", e)
            Result.failure(e)
        }
    }
    
    /**
     * Upload a single measurement to server
     */
    private suspend fun uploadMeasurement(measurement: MeasurementEntity) {
        try {
            // Check if server is reachable
            if (!networkMonitor.isServerReachable()) {
                Log.w(TAG, "Server not reachable")
                return
            }
            
            // Parse parameters
            val parametersMap = gson.fromJson<Map<String, Any>>(
                measurement.parameters,
                Map::class.java
            ) as? Map<String, Any> ?: emptyMap()
            
            // Create upload request
            val request = MeasurementUploadRequest(
                timestamp = measurement.timestamp,
                technique = measurement.technique,
                deviceName = measurement.deviceName,
                deviceSerialNumber = measurement.deviceSerialNumber,
                parameters = parametersMap,
                dataPoints = measurement.dataPoints.map { 
                    DataPointDto(
                        voltage = it.voltage,
                        current = it.current,
                        time = it.time
                    )
                }
            )
            
            // Upload to server
            val response = ApiClient.apiService.uploadMeasurement(request)
            
            if (response.isSuccessful && response.body()?.success == true) {
                // Mark as synced
                measurementDao.markAsSynced(measurement.id)
                Log.d(TAG, "Measurement ${measurement.id} uploaded successfully")
            } else {
                val errorMsg = response.body()?.message ?: "Upload failed: ${response.code()}"
                measurementDao.recordSyncAttempt(
                    measurement.id,
                    System.currentTimeMillis(),
                    errorMsg
                )
                Log.w(TAG, "Upload failed: $errorMsg")
            }
            
        } catch (e: Exception) {
            measurementDao.recordSyncAttempt(
                measurement.id,
                System.currentTimeMillis(),
                e.message
            )
            Log.e(TAG, "Error uploading measurement", e)
        }
    }
    
    /**
     * Get all measurements (synced and unsynced)
     */
    fun getAllMeasurements(): Flow<List<MeasurementEntity>> {
        return measurementDao.getAllMeasurements()
    }
    
    /**
     * Get count of unsynced measurements
     */
    fun getUnsyncedCount(): Flow<Int> {
        return measurementDao.getUnsyncedCount()
    }
    
    /**
     * Trigger immediate sync
     */
    fun triggerSync() {
        syncManager.triggerImmediateSync()
    }
    
    /**
     * Check if network is available
     */
    fun isNetworkAvailable(): Boolean {
        return networkMonitor.isNetworkAvailable()
    }
    
    /**
     * Flow of network availability
     */
    val networkAvailable: Flow<Boolean> = networkMonitor.networkAvailable
    
    /**
     * Delete old synced measurements (older than 30 days)
     */
    suspend fun cleanupOldMeasurements() {
        val thirtyDaysAgo = System.currentTimeMillis() - (30 * 24 * 60 * 60 * 1000L)
        measurementDao.deleteSyncedOlderThan(thirtyDaysAgo)
        Log.d(TAG, "Cleaned up measurements older than 30 days")
    }
    
    companion object {
        private const val TAG = "MeasurementRepository"
    }
}
