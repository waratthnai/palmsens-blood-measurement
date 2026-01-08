package com.palmsens.bloodmeasurement.app.database

import androidx.room.*
import kotlinx.coroutines.flow.Flow

/**
 * Data Access Object for measurements
 */
@Dao
interface MeasurementDao {
    
    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(measurement: MeasurementEntity): Long
    
    @Update
    suspend fun update(measurement: MeasurementEntity)
    
    @Delete
    suspend fun delete(measurement: MeasurementEntity)
    
    @Query("SELECT * FROM measurements ORDER BY timestamp DESC")
    fun getAllMeasurements(): Flow<List<MeasurementEntity>>
    
    @Query("SELECT * FROM measurements WHERE isSynced = 0 ORDER BY timestamp ASC")
    suspend fun getUnsyncedMeasurements(): List<MeasurementEntity>
    
    @Query("SELECT * FROM measurements WHERE id = :id")
    suspend fun getMeasurementById(id: Long): MeasurementEntity?
    
    @Query("SELECT COUNT(*) FROM measurements WHERE isSynced = 0")
    fun getUnsyncedCount(): Flow<Int>
    
    @Query("UPDATE measurements SET isSynced = 1, syncError = NULL WHERE id = :id")
    suspend fun markAsSynced(id: Long)
    
    @Query("UPDATE measurements SET syncAttempts = syncAttempts + 1, lastSyncAttempt = :timestamp, syncError = :error WHERE id = :id")
    suspend fun recordSyncAttempt(id: Long, timestamp: Long, error: String?)
    
    @Query("DELETE FROM measurements WHERE isSynced = 1 AND timestamp < :timestamp")
    suspend fun deleteSyncedOlderThan(timestamp: Long)
    
    @Query("SELECT * FROM measurements WHERE isSynced = 1 ORDER BY timestamp DESC LIMIT :limit")
    fun getSyncedMeasurements(limit: Int = 100): Flow<List<MeasurementEntity>>
}
