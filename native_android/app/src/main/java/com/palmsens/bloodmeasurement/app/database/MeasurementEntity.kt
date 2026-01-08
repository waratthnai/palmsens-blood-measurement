package com.palmsens.bloodmeasurement.app.database

import androidx.room.Entity
import androidx.room.PrimaryKey
import androidx.room.TypeConverter
import androidx.room.TypeConverters
import com.google.gson.Gson
import com.google.gson.reflect.TypeToken

/**
 * Simple data point class for Room
 */
data class DataPoint(
    val voltage: Double,
    val current: Double,
    val time: Double
)

/**
 * Room Entity for storing measurement data offline
 */
@Entity(tableName = "measurements")
@TypeConverters(Converters::class)
data class MeasurementEntity(
    @PrimaryKey(autoGenerate = true)
    val id: Long = 0,
    
    val timestamp: Long,
    val technique: String, // CA, CV, DPV, SWV, LSV
    val deviceName: String,
    val deviceSerialNumber: String?,
    
    // Measurement parameters (JSON string)
    val parameters: String,
    
    // Measurement data points (JSON array)
    val dataPoints: List<DataPoint>,
    
    // Sync status
    val isSynced: Boolean = false,
    val syncAttempts: Int = 0,
    val lastSyncAttempt: Long? = null,
    val syncError: String? = null
)

/**
 * Type converters for Room
 */
class Converters {
    private val gson = Gson()
    
    @TypeConverter
    fun fromDataPointList(value: List<DataPoint>): String {
        return gson.toJson(value)
    }
    
    @TypeConverter
    fun toDataPointList(value: String): List<DataPoint> {
        val listType = object : TypeToken<List<DataPoint>>() {}.type
        return gson.fromJson(value, listType)
    }
}
