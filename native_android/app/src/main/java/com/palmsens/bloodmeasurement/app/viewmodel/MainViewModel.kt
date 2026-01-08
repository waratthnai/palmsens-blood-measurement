package com.palmsens.bloodmeasurement.app.viewmodel

import android.app.Application
import android.hardware.usb.UsbManager
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.palmsens.bloodmeasurement.app.MainActivity
import com.palmsens.bloodmeasurement.app.data.*
import com.palmsens.bloodmeasurement.app.measurement.MeasurementController
import com.palmsens.bloodmeasurement.app.usb.UsbSerialManager
import com.palmsens.bloodmeasurement.app.repository.MeasurementRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

/**
 * Main ViewModel for the application
 */
class MainViewModel(application: Application) : AndroidViewModel(application) {
    
    private val usbManager = UsbSerialManager(application)
    private val measurementController = MeasurementController(usbManager)
    private val measurementRepository = MeasurementRepository(application)
    private var mainActivity: MainActivity? = null
    
    // Navigation callback for USB events
    private var navigationCallback: ((String) -> Unit)? = null
    
    // Device discovery
    private val _devices = MutableStateFlow<List<UsbDeviceInfo>>(emptyList())
    val devices: StateFlow<List<UsbDeviceInfo>> = _devices.asStateFlow()
    
    private val _isScanning = MutableStateFlow(false)
    val isScanning: StateFlow<Boolean> = _isScanning.asStateFlow()
    
    // Connection state
    val connectionState = usbManager.connectionState
    
    // Measurement state
    val measurementState = measurementController.measurementState
    val measurementData = measurementController.currentData
    
    // Selected technique
    private val _selectedTechnique = MutableStateFlow(MeasurementTechnique.CHRONOAMPEROMETRY)
    val selectedTechnique: StateFlow<MeasurementTechnique> = _selectedTechnique.asStateFlow()
    
    // CA Parameters
    private val _caParams = MutableStateFlow(
        MeasurementParameters.ChronoamperometryParams()
    )
    val caParams: StateFlow<MeasurementParameters.ChronoamperometryParams> = 
        _caParams.asStateFlow()
    
    // CV Parameters
    private val _cvParams = MutableStateFlow(
        MeasurementParameters.CyclicVoltammetryParams()
    )
    val cvParams: StateFlow<MeasurementParameters.CyclicVoltammetryParams> = 
        _cvParams.asStateFlow()
    
    // UI state
    private val _errorMessage = MutableStateFlow<String?>(null)
    val errorMessage: StateFlow<String?> = _errorMessage.asStateFlow()
    
    // Measurement history
    private val _measurementHistory = MutableStateFlow<List<MeasurementResult>>(emptyList())
    val measurementHistory: StateFlow<List<MeasurementResult>> = _measurementHistory.asStateFlow()
    
    // Sync status
    val unsyncedCount = measurementRepository.getUnsyncedCount()
    val networkAvailable = measurementRepository.networkAvailable
    
    /**
     * Set activity reference for USB permission
     */
    fun setActivity(activity: MainActivity) {
        mainActivity = activity
    }
    
    /**
     * Set navigation callback for USB events
     */
    fun setNavigationCallback(callback: (String) -> Unit) {
        navigationCallback = callback
    }
    
    /**
     * Scan for USB devices
     */
    fun scanForDevices() {
        viewModelScope.launch {
            _isScanning.value = true
            try {
                val discoveredDevices = usbManager.discoverDevices()
                _devices.value = discoveredDevices
            } catch (e: Exception) {
                _errorMessage.value = "Scan failed: ${e.message}"
            } finally {
                _isScanning.value = false
            }
        }
    }
    
    /**
     * Connect to device with USB permission
     */
    fun connectToDevice(device: UsbDeviceInfo) {
        viewModelScope.launch {
            try {
                android.util.Log.d("MainViewModel", "Connecting to device: ${device.name}")
                
                // Get Android UsbManager
                val systemUsbManager = getApplication<Application>()
                    .getSystemService(android.content.Context.USB_SERVICE) as UsbManager
                
                // Find the actual USB device
                val usbDevice = systemUsbManager.deviceList.values.firstOrNull {
                    it.deviceName == device.deviceName
                }
                
                if (usbDevice == null) {
                    android.util.Log.e("MainViewModel", "Device not found: ${device.deviceName}")
                    _errorMessage.value = "ไม่พบอุปกรณ์"
                    return@launch
                }
                
                android.util.Log.d("MainViewModel", "USB Device found: ${usbDevice.deviceName}")
                
                // Check permission
                if (!systemUsbManager.hasPermission(usbDevice)) {
                    android.util.Log.d("MainViewModel", "Requesting USB permission...")
                    // Request permission
                    mainActivity?.requestUsbPermission(systemUsbManager, usbDevice)
                    return@launch
                }
                
                android.util.Log.d("MainViewModel", "USB permission granted, connecting...")
                
                // Connect to device
                val result = usbManager.connect(device)
                if (result.isFailure) {
                    android.util.Log.e("MainViewModel", "Connection failed: ${result.exceptionOrNull()?.message}")
                    _errorMessage.value = result.exceptionOrNull()?.message 
                        ?: "การเชื่อมต่อล้มเหลว"
                } else {
                    android.util.Log.d("MainViewModel", "Connected successfully!")
                }
            } catch (e: Exception) {
                android.util.Log.e("MainViewModel", "Exception: ${e.message}", e)
                _errorMessage.value = "ข้อผิดพลาด: ${e.message}"
            }
        }
    }
    
    /**
     * Disconnect from device
     */
    fun disconnect() {
        viewModelScope.launch {
            usbManager.disconnect()
            // Trigger navigation callback to return to device list
            navigationCallback?.invoke("device_list")
        }
    }
    
    /**
     * Set selected technique
     */
    fun setTechnique(technique: MeasurementTechnique) {
        _selectedTechnique.value = technique
        // Clear measurement data when changing technique
        measurementController.clearData()
    }
    
    /**
     * Update CA parameters
     */
    fun updateCAParams(
        potential: Double? = null,
        duration: Double? = null,
        interval: Double? = null
    ) {
        _caParams.value = _caParams.value.copy(
            potential = potential ?: _caParams.value.potential,
            duration = duration ?: _caParams.value.duration,
            interval = interval ?: _caParams.value.interval
        )
    }
    
    /**
     * Update CV parameters
     */
    fun updateCVParams(
        startPotential: Double? = null,
        vertex1: Double? = null,
        vertex2: Double? = null,
        scanRate: Double? = null,
        cycles: Int? = null
    ) {
        _cvParams.value = _cvParams.value.copy(
            startPotential = startPotential ?: _cvParams.value.startPotential,
            vertex1 = vertex1 ?: _cvParams.value.vertex1,
            vertex2 = vertex2 ?: _cvParams.value.vertex2,
            scanRate = scanRate ?: _cvParams.value.scanRate,
            cycles = cycles ?: _cvParams.value.cycles
        )
    }
    
    /**
     * Start measurement
     */
    fun startMeasurement() {
        viewModelScope.launch {
            val result = when (_selectedTechnique.value) {
                MeasurementTechnique.CHRONOAMPEROMETRY -> {
                    measurementController.runChronoamperometry(_caParams.value)
                }
                MeasurementTechnique.CYCLIC_VOLTAMMETRY -> {
                    measurementController.runCyclicVoltammetry(_cvParams.value)
                }
                MeasurementTechnique.LINEAR_SWEEP -> {
                    measurementController.runLinearSweep(
                        MeasurementParameters.LinearSweepParams()
                    )
                }
                MeasurementTechnique.DIFFERENTIAL_PULSE -> {
                    measurementController.runDifferentialPulse(
                        MeasurementParameters.DifferentialPulseParams()
                    )
                }
                MeasurementTechnique.SQUARE_WAVE -> {
                    measurementController.runSquareWave(
                        MeasurementParameters.SquareWaveParams()
                    )
                }
                MeasurementTechnique.NORMAL_PULSE -> {
                    measurementController.runNormalPulse(
                        MeasurementParameters.NormalPulseParams()
                    )
                }
                MeasurementTechnique.AC_VOLTAMMETRY -> {
                    measurementController.runACVoltammetry(
                        MeasurementParameters.ACVoltammetryParams()
                    )
                }
                MeasurementTechnique.POTENTIOMETRY -> {
                    measurementController.runPotentiometry(
                        MeasurementParameters.PotentiometryParams()
                    )
                }
                MeasurementTechnique.OPEN_CIRCUIT -> {
                    measurementController.runOpenCircuit(
                        MeasurementParameters.OpenCircuitParams()
                    )
                }
                MeasurementTechnique.PULSED_AMPEROMETRIC -> {
                    measurementController.runPulsedAmperometric(
                        MeasurementParameters.PulsedAmperometricParams()
                    )
                }
                MeasurementTechnique.FAST_AMPEROMETRY -> {
                    measurementController.runFastAmperometry(
                        MeasurementParameters.FastAmperometryParams()
                    )
                }
                MeasurementTechnique.IMPEDANCE_SPECTROSCOPY -> {
                    measurementController.runImpedanceSpectroscopy(
                        MeasurementParameters.ImpedanceSpectroscopyParams()
                    )
                }
            }
            
            if (result.isSuccess) {
                // Save to history when measurement completes successfully
                result.getOrNull()?.let { measurementResult ->
                    saveMeasurementToHistory(measurementResult)
                    
                    // Save to repository (will auto-sync if online)
                    val deviceInfo = (connectionState.value as? ConnectionState.Connected)?.deviceInfo
                    measurementRepository.saveMeasurement(
                        measurementResult,
                        deviceInfo?.name ?: "Unknown Device",
                        deviceInfo?.serialNumber
                    )
                    
                    android.util.Log.d("MainViewModel", "Measurement saved: ${measurementResult.dataPointCount} points")
                }
            } else {
                _errorMessage.value = result.exceptionOrNull()?.message 
                    ?: "Measurement failed"
            }
        }
    }
    
    /**
     * Stop measurement
     */
    fun stopMeasurement() {
        viewModelScope.launch {
            measurementController.stopMeasurement()
        }
    }
    
    /**
     * Clear measurement data
     */
    fun clearData() {
        measurementController.clearData()
    }
    
    /**
     * Clear error message
     */
    fun clearError() {
        _errorMessage.value = null
    }
    
    /**
     * Clear measurement history
     */
    fun clearHistory() {
        _measurementHistory.value = emptyList()
    }
    
    /**
     * Save measurement to history
     */
    private fun saveMeasurementToHistory(result: MeasurementResult) {
        val currentHistory = _measurementHistory.value.toMutableList()
        currentHistory.add(0, result) // Add to beginning
        _measurementHistory.value = currentHistory
    }
    
    /**
     * Trigger manual sync
     */
    fun triggerSync() {
        measurementRepository.triggerSync()
        android.util.Log.d("MainViewModel", "Manual sync triggered")
    }
    
    override fun onCleared() {
        super.onCleared()
        viewModelScope.launch {
            usbManager.disconnect()
        }
    }
}
