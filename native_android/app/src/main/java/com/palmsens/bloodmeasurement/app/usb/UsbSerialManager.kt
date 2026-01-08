package com.palmsens.bloodmeasurement.app.usb

import android.content.Context
import android.hardware.usb.UsbDevice
import android.hardware.usb.UsbManager
import android.util.Log
import com.hoho.android.usbserial.driver.UsbSerialDriver
import com.hoho.android.usbserial.driver.UsbSerialPort
import com.hoho.android.usbserial.driver.UsbSerialProber
import com.palmsens.bloodmeasurement.app.data.UsbDeviceInfo
import com.palmsens.bloodmeasurement.app.data.ConnectionState
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.withContext
import java.io.IOException

/**
 * Manager for USB Serial communication with PalmSens devices
 * Port from Python src/palmsens_connector.py
 */
class UsbSerialManager(private val context: Context) {
    
    private val usbManager: UsbManager = 
        context.getSystemService(Context.USB_SERVICE) as UsbManager
    
    private var serialPort: UsbSerialPort? = null
    private var currentDevice: UsbDevice? = null
    
    private val _connectionState = MutableStateFlow<ConnectionState>(ConnectionState.Disconnected)
    val connectionState: StateFlow<ConnectionState> = _connectionState.asStateFlow()
    
    // PalmSens standard baudrate
    companion object {
        const val BAUDRATE = 115200
        const val DATA_BITS = 8
        const val STOP_BITS = UsbSerialPort.STOPBITS_1
        const val PARITY = UsbSerialPort.PARITY_NONE
        const val READ_TIMEOUT = 2000 // ms - increased for PalmSens
        const val WRITE_TIMEOUT = 2000 // ms
        const val BUFFER_SIZE = 16384 // 16KB buffer for larger data packets
    }
    
    /**
     * Discover all USB devices
     * Equivalent to Python discover_devices()
     */
    suspend fun discoverDevices(): List<UsbDeviceInfo> = withContext(Dispatchers.IO) {
        val availableDrivers = UsbSerialProber.getDefaultProber().findAllDrivers(usbManager)
        
        availableDrivers.map { driver ->
            val device = driver.device
            UsbDeviceInfo(
                deviceName = device.deviceName,
                vendorId = device.vendorId,
                productId = device.productId,
                serialNumber = try { device.serialNumber } catch (e: Exception) { null },
                manufacturer = try { device.manufacturerName } catch (e: Exception) { null },
                product = try { device.productName } catch (e: Exception) { null }
            )
        }
    }
    
    /**
     * Connect to USB device
     * Equivalent to Python connect()
     */
    suspend fun connect(deviceInfo: UsbDeviceInfo): Result<Boolean> = withContext(Dispatchers.IO) {
        try {
            _connectionState.value = ConnectionState.Connecting
            
            // Find the USB device
            val device = usbManager.deviceList.values.firstOrNull { 
                it.deviceName == deviceInfo.deviceName 
            } ?: return@withContext Result.failure(
                Exception("Device not found: ${deviceInfo.deviceName}")
            )
            
            currentDevice = device
            
            // Get USB serial driver
            val driver = UsbSerialProber.getDefaultProber().probeDevice(device)
                ?: return@withContext Result.failure(
                    Exception("No USB serial driver for device")
                )
            
            // Check permission
            if (!usbManager.hasPermission(device)) {
                return@withContext Result.failure(
                    Exception("USB permission denied")
                )
            }
            
            // Open connection
            val connection = usbManager.openDevice(device)
                ?: return@withContext Result.failure(
                    Exception("Cannot open device connection")
                )
            
            // Get port and configure
            val port = driver.ports[0]
            port.open(connection)
            port.setParameters(BAUDRATE, DATA_BITS, STOP_BITS, PARITY)
            
            // CRITICAL: Set read buffer size to prevent "Read buffer too small" error
            // The usb-serial-for-android library has internal buffer limits
            // We need to explicitly set a larger buffer for PalmSens data
            try {
                // Use reflection to access internal buffer if available
                val readBufferField = port.javaClass.getDeclaredField("mReadBuffer")
                readBufferField.isAccessible = true
                readBufferField.set(port, ByteArray(BUFFER_SIZE))
            } catch (e: Exception) {
                // If reflection fails, the library will use its default buffer
                Log.w("UsbSerialManager", "Could not set read buffer size: ${e.message}")
            }
            
            port.dtr = true
            port.rts = true
            
            serialPort = port
            
            _connectionState.value = ConnectionState.Connected(deviceInfo)
            
            Result.success(true)
            
        } catch (e: Exception) {
            _connectionState.value = ConnectionState.Error(e.message ?: "Connection failed")
            Result.failure(e)
        }
    }
    
    /**
     * Disconnect from device
     */
    suspend fun disconnect() = withContext(Dispatchers.IO) {
        try {
            serialPort?.close()
            serialPort = null
            currentDevice = null
            
            _connectionState.value = ConnectionState.Disconnected
        } catch (e: Exception) {
            // Ignore disconnect errors
        }
    }
    
    /**
     * Send command to device
     * Equivalent to Python device.write()
     */
    suspend fun sendCommand(command: String): Result<Unit> = withContext(Dispatchers.IO) {
        try {
            val port = serialPort ?: return@withContext Result.failure(
                IOException("Port not open")
            )
            
            val data = command.toByteArray(Charsets.UTF_8)
            port.write(data, WRITE_TIMEOUT)
            
            return@withContext Result.success(Unit)
            
        } catch (e: IOException) {
            return@withContext Result.failure(e)
        }
    }
    
    /**
     * Read data from device
     * Equivalent to Python device.read()
     */
    suspend fun readData(maxBytes: Int = BUFFER_SIZE): Result<String> = withContext(Dispatchers.IO) {
        try {
            val port = serialPort ?: return@withContext Result.failure(
                Exception("No device connected")
            )
            
            // Use chunked reading to avoid buffer overflow
            val chunkSize = 4096 // Read 4KB at a time
            val totalData = StringBuilder()
            var totalBytesRead = 0
            
            while (totalBytesRead < maxBytes) {
                val remainingBytes = (maxBytes - totalBytesRead).coerceAtMost(chunkSize)
                val buffer = ByteArray(remainingBytes)
                
                try {
                    val bytesRead = port.read(buffer, READ_TIMEOUT)
                    
                    if (bytesRead > 0) {
                        val chunk = String(buffer, 0, bytesRead, Charsets.UTF_8)
                        totalData.append(chunk)
                        totalBytesRead += bytesRead
                        
                        Log.d("UsbSerialManager", "Read chunk: $bytesRead bytes (total: $totalBytesRead)")
                    } else {
                        // No more data available
                        break
                    }
                } catch (e: IOException) {
                    if (totalBytesRead > 0) {
                        // Return what we got so far
                        Log.w("UsbSerialManager", "Read interrupted after $totalBytesRead bytes: ${e.message}")
                        break
                    } else {
                        throw e
                    }
                }
            }
            
            Result.success(totalData.toString())
            
        } catch (e: IOException) {
            Log.e("UsbSerialManager", "Read error: ${e.message}")
            Result.failure(e)
        }
    }
    
    /**
     * Read line from device (until \n)
     */
    suspend fun readLine(): Result<String> = withContext(Dispatchers.IO) {
        try {
            val port = serialPort ?: return@withContext Result.failure(
                Exception("No device connected")
            )
            
            val buffer = StringBuilder()
            val singleByte = ByteArray(1)
            var attempts = 0
            val maxAttempts = 100
            
            while (attempts < maxAttempts) {
                val read = port.read(singleByte, READ_TIMEOUT)
                if (read > 0) {
                    val char = singleByte[0].toInt().toChar()
                    if (char == '\n') {
                        break
                    }
                    buffer.append(char)
                    attempts = 0 // Reset on successful read
                } else {
                    attempts++
                }
            }
            
            Result.success(buffer.toString().trim())
            
        } catch (e: IOException) {
            Result.failure(e)
        }
    }
    
    /**
     * Get device information
     * Equivalent to Python get_device_info()
     */
    fun getDeviceInfo(): UsbDeviceInfo? {
        return when (val state = _connectionState.value) {
            is ConnectionState.Connected -> state.deviceInfo
            else -> null
        }
    }
    
    /**
     * Check if device is still physically connected
     */
    fun isDeviceConnected(): Boolean {
        return try {
            val device = currentDevice
            if (device == null || serialPort == null) {
                false
            } else {
                // Check if device is still in USB device list
                val stillConnected = usbManager.deviceList.values.any { 
                    it.deviceName == device.deviceName 
                }
                
                if (!stillConnected && _connectionState.value is ConnectionState.Connected) {
                    Log.w("UsbSerialManager", "Device disconnected unexpectedly")
                    _connectionState.value = ConnectionState.Disconnected
                }
                
                stillConnected
            }
        } catch (e: Exception) {
            Log.e("UsbSerialManager", "Error checking device connection: ${e.message}")
            false
        }
    }
    
    /**
     * Check if connected
     */
    fun isConnected(): Boolean {
        val isOpen = serialPort != null && _connectionState.value is ConnectionState.Connected
        
        // Also verify physical connection
        if (isOpen && !isDeviceConnected()) {
            return false
        }
        
        return isOpen
    }
}
