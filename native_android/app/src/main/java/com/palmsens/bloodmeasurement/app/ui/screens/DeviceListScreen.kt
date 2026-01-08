package com.palmsens.bloodmeasurement.app.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.palmsens.bloodmeasurement.app.data.ConnectionState
import com.palmsens.bloodmeasurement.app.data.UsbDeviceInfo
import com.palmsens.bloodmeasurement.app.util.LocalizationManager
import com.palmsens.bloodmeasurement.app.util.Strings
import com.palmsens.bloodmeasurement.app.util.observeLanguage
import com.palmsens.bloodmeasurement.app.viewmodel.MainViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DeviceListScreen(
    viewModel: MainViewModel,
    onDeviceConnected: () -> Unit
) {
    val devices by viewModel.devices.collectAsState()
    val isScanning by viewModel.isScanning.collectAsState()
    val connectionState by viewModel.connectionState.collectAsState()
    val currentLanguage = observeLanguage()
    val snackbarHostState = remember { SnackbarHostState() }
    
    // Show snackbar only once when scanning starts
    var hasShownScanningMessage by remember { mutableStateOf(false) }
    
    LaunchedEffect(isScanning) {
        if (isScanning && !hasShownScanningMessage && devices.isEmpty()) {
            snackbarHostState.showSnackbar(
                message = if (currentLanguage == LocalizationManager.Language.THAI) 
                    "กำลังค้นหาอุปกรณ์..." 
                else 
                    "Scanning for devices...",
                duration = SnackbarDuration.Short
            )
            hasShownScanningMessage = true
        }
    }
    
    // Auto-scan continuously and auto-connect
    LaunchedEffect(Unit) {
        viewModel.scanForDevices()
        // Continue scanning every 2 seconds
        while (true) {
            kotlinx.coroutines.delay(2000)
            if (connectionState !is ConnectionState.Connected) {
                viewModel.scanForDevices()
            }
        }
    }
    
    // Auto-connect to first device found
    LaunchedEffect(devices) {
        if (devices.isNotEmpty() && connectionState !is ConnectionState.Connected && connectionState !is ConnectionState.Connecting) {
            val firstDevice = devices.first()
            android.util.Log.d("DeviceListScreen", "Auto-connecting to: ${firstDevice.name}")
            viewModel.connectToDevice(firstDevice)
        }
    }
    
    // Modern centered screen with snackbar
    Scaffold(
        snackbarHost = { 
            SnackbarHost(hostState = snackbarHostState) { data ->
                Snackbar(
                    snackbarData = data,
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    contentColor = MaterialTheme.colorScheme.onPrimaryContainer,
                    modifier = Modifier.padding(12.dp)
                )
            }
        }
    ) { paddingValues ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues),
            contentAlignment = Alignment.Center
        ) {
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center,
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(32.dp)
            ) {
                // Modern icon with card background
                Card(
                    modifier = Modifier.size(140.dp),
                    colors = CardDefaults.cardColors(
                        containerColor = when (connectionState) {
                            is ConnectionState.Connected -> MaterialTheme.colorScheme.primaryContainer
                            is ConnectionState.Connecting -> MaterialTheme.colorScheme.tertiaryContainer
                            else -> MaterialTheme.colorScheme.surfaceVariant
                        }
                    ),
                    elevation = CardDefaults.cardElevation(defaultElevation = 8.dp)
                ) {
                    Box(
                        modifier = Modifier.fillMaxSize(),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = when (connectionState) {
                                is ConnectionState.Connected -> "✅"
                                is ConnectionState.Connecting -> "⏳"
                                else -> "📡"
                            },
                            fontSize = 72.sp
                        )
                    }
                }
                
                Spacer(modifier = Modifier.height(32.dp))
                
                // Main status text
                Text(
                    text = when (connectionState) {
                        is ConnectionState.Connected -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "เชื่อมต่อแล้ว"
                            } else {
                                "Connected"
                            }
                        }
                        is ConnectionState.Connecting -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "กำลังเชื่อมต่อ"
                            } else {
                                "Connecting"
                            }
                        }
                        else -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "รออุปกรณ์"
                            } else {
                                "Waiting for Device"
                            }
                        }
                    },
                    fontSize = 28.sp,
                    fontWeight = FontWeight.Bold,
                    textAlign = TextAlign.Center,
                    color = MaterialTheme.colorScheme.onSurface
                )
                
                Spacer(modifier = Modifier.height(12.dp))
                
                // Device name (if connected/connecting)
                if (connectionState is ConnectionState.Connected) {
                    val device = (connectionState as ConnectionState.Connected).deviceInfo
                    Card(
                        colors = CardDefaults.cardColors(
                            containerColor = MaterialTheme.colorScheme.primaryContainer.copy(alpha = 0.5f)
                        )
                    ) {
                        Text(
                            text = device.name,
                            fontSize = 16.sp,
                            color = MaterialTheme.colorScheme.primary,
                            fontWeight = FontWeight.Medium,
                            modifier = Modifier.padding(horizontal = 16.dp, vertical = 8.dp)
                        )
                    }
                } else if (devices.isNotEmpty()) {
                    Text(
                        text = devices.first().name,
                        fontSize = 14.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        textAlign = TextAlign.Center
                    )
                }
                
                // Progress indicator
                if (connectionState is ConnectionState.Connecting || (isScanning && connectionState !is ConnectionState.Connected)) {
                    Spacer(modifier = Modifier.height(24.dp))
                    CircularProgressIndicator(
                        modifier = Modifier.size(36.dp),
                        strokeWidth = 3.dp,
                        color = MaterialTheme.colorScheme.primary
                    )
                }
                
                // Helper text
                Spacer(modifier = Modifier.height(24.dp))
                Text(
                    text = when (connectionState) {
                        is ConnectionState.Connected -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "พร้อมใช้งาน"
                            } else {
                                "Ready to measure"
                            }
                        }
                        is ConnectionState.Connecting -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "กำลังเชื่อมต่ออุปกรณ์"
                            } else {
                                "Establishing connection"
                            }
                        }
                        else -> {
                            if (currentLanguage == LocalizationManager.Language.THAI) {
                                "เสียบอุปกรณ์ PalmSens\nผ่าน USB-OTG"
                            } else {
                                "Plug in PalmSens device\nvia USB-OTG"
                            }
                        }
                    },
                    fontSize = 14.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    textAlign = TextAlign.Center,
                    lineHeight = 20.sp
                )
                
                // Device count badge (bottom)
                if (devices.isNotEmpty() && connectionState !is ConnectionState.Connected) {
                    Spacer(modifier = Modifier.height(32.dp))
                    Surface(
                        shape = MaterialTheme.shapes.small,
                        color = MaterialTheme.colorScheme.primaryContainer,
                        tonalElevation = 2.dp
                    ) {
                        Row(
                            modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp),
                            horizontalArrangement = Arrangement.spacedBy(6.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Text(
                                text = "✓",
                                fontSize = 14.sp,
                                color = MaterialTheme.colorScheme.primary
                            )
                            Text(
                                text = if (currentLanguage == LocalizationManager.Language.THAI) {
                                    "พบอุปกรณ์ ${devices.size} เครื่อง"
                                } else {
                                    "${devices.size} device(s) found"
                                },
                                fontSize = 12.sp,
                                fontWeight = FontWeight.Medium,
                                color = MaterialTheme.colorScheme.onPrimaryContainer
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun InfoRow(label: String, value: String) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 4.dp),
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Text(
            text = label,
            fontSize = 14.sp,
            fontWeight = FontWeight.Medium,
            color = MaterialTheme.colorScheme.onSecondaryContainer
        )
        Text(
            text = value,
            fontSize = 14.sp,
            color = MaterialTheme.colorScheme.onSecondaryContainer
        )
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DeviceCard(
    device: UsbDeviceInfo,
    onConnect: () -> Unit
) {
    val isPalmSens = device.name.contains("PalmSens", ignoreCase = true) ||
                     device.vendorId == 0x10C4 || // Silicon Labs (commonly used by PalmSens)
                     device.name.contains("Sensit", ignoreCase = true)
    
    Card(
        onClick = { onConnect() },
        modifier = Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(
            containerColor = if (isPalmSens) 
                MaterialTheme.colorScheme.primaryContainer
            else 
                MaterialTheme.colorScheme.surfaceVariant
        )
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = if (isPalmSens) "🔬 ${device.name}" else device.name,
                    fontSize = 16.sp,
                    fontWeight = FontWeight.Bold
                )
                
                Spacer(modifier = Modifier.height(4.dp))
                
                Text(
                    text = "VID: ${device.vendorId.toString(16).uppercase()} | PID: ${device.productId.toString(16).uppercase()}",
                    fontSize = 12.sp,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                
                Text(
                    text = Strings.tapToConnect(),
                    fontSize = 11.sp,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }
            
            Text(
                text = "→",
                fontSize = 24.sp,
                color = MaterialTheme.colorScheme.primary
            )
        }
    }
}
