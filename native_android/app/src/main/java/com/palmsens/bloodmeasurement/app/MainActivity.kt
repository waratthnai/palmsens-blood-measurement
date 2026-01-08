package com.palmsens.bloodmeasurement.app

import android.Manifest
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.PackageManager
import android.hardware.usb.UsbManager
import android.os.Build
import android.os.Bundle
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.activity.viewModels
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Language
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarDefaults
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.core.content.ContextCompat
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import com.palmsens.bloodmeasurement.app.ui.components.BottomNavigationBar
import com.palmsens.bloodmeasurement.app.ui.screens.DataScreen
import com.palmsens.bloodmeasurement.app.ui.screens.DeviceListScreen
import com.palmsens.bloodmeasurement.app.ui.screens.GraphScreen
import com.palmsens.bloodmeasurement.app.ui.screens.MeasurementScreen
import com.palmsens.bloodmeasurement.app.ui.theme.PalmSensBloodMeasurementTheme
import com.palmsens.bloodmeasurement.app.util.LocalizationManager
import com.palmsens.bloodmeasurement.app.util.Strings
import com.palmsens.bloodmeasurement.app.util.observeLanguage
import com.palmsens.bloodmeasurement.app.viewmodel.MainViewModel

class MainActivity : ComponentActivity() {
    
    private val viewModel: MainViewModel by viewModels()
    
    // Navigation controller reference for auto-navigation on USB events
    private var navigationController: NavHostController? = null
    
    private val ACTION_USB_PERMISSION = "com.palmsens.bloodmeasurement.USB_PERMISSION"
    
    private val usbReceiver = object : BroadcastReceiver() {
        override fun onReceive(context: Context, intent: Intent) {
            when (intent.action) {
                ACTION_USB_PERMISSION -> {
                    synchronized(this) {
                        val device = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                            intent.getParcelableExtra(UsbManager.EXTRA_DEVICE, android.hardware.usb.UsbDevice::class.java)
                        } else {
                            @Suppress("DEPRECATION")
                            intent.getParcelableExtra(UsbManager.EXTRA_DEVICE)
                        }
                        
                        val granted = intent.getBooleanExtra(UsbManager.EXTRA_PERMISSION_GRANTED, false)
                        if (granted && device != null) {
                            // Find device info and connect
                            viewModel.devices.value.find { it.deviceName == device.deviceName }?.let {
                                viewModel.connectToDevice(it)
                            }
                        }
                    }
                }
                UsbManager.ACTION_USB_DEVICE_ATTACHED -> {
                    android.util.Log.d("MainActivity", "USB device attached")
                    // Auto scan for new device
                    viewModel.scanForDevices()
                }
                UsbManager.ACTION_USB_DEVICE_DETACHED -> {
                    Toast.makeText(context, "ถอดอุปกรณ์ USB แล้ว", Toast.LENGTH_LONG).show()
                    android.util.Log.d("MainActivity", "USB device detached")
                    // Disconnect and navigate back to device list
                    viewModel.disconnect()
                    navigationController?.navigate("device_list") {
                        popUpTo("device_list") { inclusive = true }
                    }
                }
            }
        }
    }
    
    private val permissionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { permissions ->
        val allGranted = permissions.values.all { it }
        if (allGranted) {
            Toast.makeText(this, "Permissions granted", Toast.LENGTH_SHORT).show()
        } else {
            Toast.makeText(this, "Some permissions denied", Toast.LENGTH_SHORT).show()
        }
    }
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Set activity reference in ViewModel
        viewModel.setActivity(this)
        
        // Register USB receivers (permission, attach, detach)
        val filter = IntentFilter().apply {
            addAction(ACTION_USB_PERMISSION)
            addAction(UsbManager.ACTION_USB_DEVICE_ATTACHED)
            addAction(UsbManager.ACTION_USB_DEVICE_DETACHED)
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            registerReceiver(usbReceiver, filter, RECEIVER_NOT_EXPORTED)
        } else {
            registerReceiver(usbReceiver, filter)
        }
        
        android.util.Log.d("MainActivity", "USB monitoring started")
        
        // Check and request permissions
        checkPermissions()
        
        setContent {
            PalmSensBloodMeasurementTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    AppNavigation(viewModel)
                }
            }
        }
    }
    
    override fun onDestroy() {
        super.onDestroy()
        try {
            unregisterReceiver(usbReceiver)
        } catch (e: Exception) {
            // Receiver not registered
        }
    }
    
    private fun checkPermissions() {
        val permissions = mutableListOf<String>()
        
        // Storage permissions for Android < 13
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(
                    this,
                    Manifest.permission.WRITE_EXTERNAL_STORAGE
                ) != PackageManager.PERMISSION_GRANTED
            ) {
                permissions.add(Manifest.permission.WRITE_EXTERNAL_STORAGE)
            }
        }
        
        if (permissions.isNotEmpty()) {
            permissionLauncher.launch(permissions.toTypedArray())
        }
    }
    
    fun requestUsbPermission(usbManager: UsbManager, device: android.hardware.usb.UsbDevice) {
        val permissionIntent = PendingIntent.getBroadcast(
            this,
            0,
            Intent(ACTION_USB_PERMISSION),
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                PendingIntent.FLAG_IMMUTABLE
            } else {
                0
            }
        )
        usbManager.requestPermission(device, permissionIntent)
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AppNavigation(viewModel: MainViewModel) {
    val navController = rememberNavController()
    val errorMessage by viewModel.errorMessage.collectAsState()
    val connectionState by viewModel.connectionState.collectAsState()
    val unsyncedCount by viewModel.unsyncedCount.collectAsState(initial = 0)
    val networkAvailable by viewModel.networkAvailable.collectAsState(initial = false)
    val currentLanguage = observeLanguage() // Observe language changes
    
    // Store navigation controller in activity for USB event handling
    LaunchedEffect(navController) {
        viewModel.setNavigationCallback { route ->
            navController.navigate(route) {
                popUpTo("device_list") { inclusive = true }
            }
        }
    }
    
    // Auto-navigate to measurement screen when connected
    LaunchedEffect(connectionState) {
        when (connectionState) {
            is com.palmsens.bloodmeasurement.app.data.ConnectionState.Connected -> {
                navController.navigate("measurement") {
                    popUpTo("device_list") { inclusive = false }
                }
            }
            is com.palmsens.bloodmeasurement.app.data.ConnectionState.Disconnected -> {
                // Navigate back to device list when disconnected
                if (navController.currentBackStackEntry?.destination?.route != "device_list") {
                    navController.navigate("device_list") {
                        popUpTo("device_list") { inclusive = true }
                    }
                }
            }
            else -> { /* Do nothing for Connecting state */ }
        }
    }
    
    // Show error toast
    LaunchedEffect(errorMessage) {
        errorMessage?.let {
            viewModel.clearError()
        }
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { 
                    Text(
                        Strings.appName(),
                        style = MaterialTheme.typography.titleMedium // ลดขนาด
                    ) 
                },
                actions = {
                    // Sync status indicator
                    if (unsyncedCount > 0) {
                        androidx.compose.material3.Badge(
                            modifier = Modifier.padding(end = 8.dp)
                        ) {
                            androidx.compose.material3.Text(
                                text = unsyncedCount.toString(),
                                style = MaterialTheme.typography.labelSmall
                            )
                        }
                    }
                    
                    // Language toggle button
                    IconButton(onClick = { LocalizationManager.toggleLanguage() }) {
                        Row(
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Default.Language,
                                contentDescription = "Change Language",
                                modifier = Modifier.size(18.dp) // ลดขนาด icon
                            )
                            Text(
                                text = if (currentLanguage == LocalizationManager.Language.THAI) "TH" else "EN",
                                style = MaterialTheme.typography.labelSmall // ลดขนาด
                            )
                        }
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        },
        bottomBar = {
            BottomNavigationBar(
                navController = navController,
                connectionState = connectionState
            )
        }
    ) { paddingValues ->
        NavHost(
            navController = navController,
            startDestination = "device_list",
            modifier = Modifier.padding(paddingValues)
        ) {
            composable("device_list") {
                DeviceListScreen(
                    viewModel = viewModel,
                    onDeviceConnected = {
                        // Auto-navigation handled by LaunchedEffect above
                    }
                )
            }
            
            composable("measurement") {
                MeasurementScreen(
                    viewModel = viewModel,
                    onMeasurementComplete = {
                        navController.navigate("graph")
                    }
                )
            }
            
            composable("graph") {
                GraphScreen(
                    viewModel = viewModel,
                    onBack = {
                        navController.popBackStack()
                    }
                )
            }
            
            composable("data") {
                DataScreen(
                    viewModel = viewModel
                )
            }
        }
    }
}
