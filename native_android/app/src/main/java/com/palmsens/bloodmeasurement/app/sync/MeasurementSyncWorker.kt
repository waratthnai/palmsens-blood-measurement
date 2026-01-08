package com.palmsens.bloodmeasurement.app.sync

import android.content.Context
import android.util.Log
import androidx.work.*
import com.google.gson.Gson
import com.palmsens.bloodmeasurement.app.database.AppDatabase
import com.palmsens.bloodmeasurement.app.network.ApiClient
import com.palmsens.bloodmeasurement.app.network.DataPointDto
import com.palmsens.bloodmeasurement.app.network.MeasurementUploadRequest
import com.palmsens.bloodmeasurement.app.network.NetworkMonitor
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.concurrent.TimeUnit

/**
 * Background worker for syncing measurements to server
 */
class MeasurementSyncWorker(
    context: Context,
    params: WorkerParameters
) : CoroutineWorker(context, params) {
    
    private val database = AppDatabase.getDatabase(context)
    private val measurementDao = database.measurementDao()
    private val networkMonitor = NetworkMonitor(context)
    private val gson = Gson()
    
    override suspend fun doWork(): Result = withContext(Dispatchers.IO) {
        try {
            Log.d(TAG, "Starting sync worker...")
            
            // Check network availability
            if (!networkMonitor.isNetworkAvailable()) {
                Log.w(TAG, "No network available, skipping sync")
                return@withContext Result.retry()
            }
            
            // Check server reachability
            if (!networkMonitor.isServerReachable()) {
                Log.w(TAG, "Server not reachable, skipping sync")
                return@withContext Result.retry()
            }
            
            // Get unsynced measurements
            val unsyncedMeasurements = measurementDao.getUnsyncedMeasurements()
            
            if (unsyncedMeasurements.isEmpty()) {
                Log.d(TAG, "No measurements to sync")
                return@withContext Result.success()
            }
            
            Log.d(TAG, "Found ${unsyncedMeasurements.size} measurements to sync")
            
            var successCount = 0
            var failureCount = 0
            
            // Sync each measurement
            for (measurement in unsyncedMeasurements) {
                try {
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
                        successCount++
                        Log.d(TAG, "Synced measurement ${measurement.id} successfully")
                    } else {
                        // Record failed attempt
                        val errorMsg = response.body()?.message ?: "Upload failed: ${response.code()}"
                        measurementDao.recordSyncAttempt(
                            measurement.id,
                            System.currentTimeMillis(),
                            errorMsg
                        )
                        failureCount++
                        Log.w(TAG, "Failed to sync measurement ${measurement.id}: $errorMsg")
                    }
                    
                } catch (e: Exception) {
                    // Record exception
                    measurementDao.recordSyncAttempt(
                        measurement.id,
                        System.currentTimeMillis(),
                        e.message
                    )
                    failureCount++
                    Log.e(TAG, "Error syncing measurement ${measurement.id}", e)
                }
            }
            
            Log.d(TAG, "Sync completed: $successCount succeeded, $failureCount failed")
            
            // Return success if at least one measurement was synced
            if (successCount > 0) {
                Result.success(workDataOf(
                    "synced_count" to successCount,
                    "failed_count" to failureCount
                ))
            } else if (failureCount > 0) {
                Result.retry()
            } else {
                Result.success()
            }
            
        } catch (e: Exception) {
            Log.e(TAG, "Sync worker failed", e)
            Result.retry()
        }
    }
    
    companion object {
        private const val TAG = "MeasurementSyncWorker"
        const val WORK_NAME = "measurement_sync"
    }
}

/**
 * Manager for scheduling and triggering sync operations
 */
class SyncManager(private val context: Context) {
    
    private val workManager = WorkManager.getInstance(context)
    
    /**
     * Schedule periodic background sync (every 15 minutes)
     */
    fun schedulePeriodicSync() {
        val constraints = Constraints.Builder()
            .setRequiredNetworkType(NetworkType.CONNECTED)
            .build()
        
        val syncRequest = PeriodicWorkRequestBuilder<MeasurementSyncWorker>(
            15, TimeUnit.MINUTES
        )
            .setConstraints(constraints)
            .setBackoffCriteria(
                BackoffPolicy.EXPONENTIAL,
                15, TimeUnit.MINUTES
            )
            .build()
        
        workManager.enqueueUniquePeriodicWork(
            MeasurementSyncWorker.WORK_NAME,
            ExistingPeriodicWorkPolicy.KEEP,
            syncRequest
        )
        
        Log.d("SyncManager", "Periodic sync scheduled")
    }
    
    /**
     * Trigger immediate sync
     */
    fun triggerImmediateSync() {
        val constraints = Constraints.Builder()
            .setRequiredNetworkType(NetworkType.CONNECTED)
            .build()
        
        val syncRequest = OneTimeWorkRequestBuilder<MeasurementSyncWorker>()
            .setConstraints(constraints)
            .setExpedited(OutOfQuotaPolicy.RUN_AS_NON_EXPEDITED_WORK_REQUEST)
            .build()
        
        workManager.enqueueUniqueWork(
            "${MeasurementSyncWorker.WORK_NAME}_immediate",
            ExistingWorkPolicy.REPLACE,
            syncRequest
        )
        
        Log.d("SyncManager", "Immediate sync triggered")
    }
    
    /**
     * Cancel all sync work
     */
    fun cancelSync() {
        workManager.cancelUniqueWork(MeasurementSyncWorker.WORK_NAME)
        Log.d("SyncManager", "Sync cancelled")
    }
    
    /**
     * Get sync status
     */
    fun getSyncStatus() = workManager.getWorkInfosForUniqueWorkLiveData(
        MeasurementSyncWorker.WORK_NAME
    )
}
