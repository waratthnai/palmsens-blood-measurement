package com.palmsens.bloodmeasurement.app.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.palmsens.bloodmeasurement.app.data.ConnectionState
import com.palmsens.bloodmeasurement.app.data.MeasurementTechnique
import com.palmsens.bloodmeasurement.app.measurement.MeasurementController
import com.palmsens.bloodmeasurement.app.util.Strings
import com.palmsens.bloodmeasurement.app.util.observeLanguage
import com.palmsens.bloodmeasurement.app.viewmodel.MainViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MeasurementScreen(
    viewModel: MainViewModel,
    onMeasurementComplete: () -> Unit
) {
    val connectionState by viewModel.connectionState.collectAsState()
    val measurementState by viewModel.measurementState.collectAsState()
    val selectedTechnique by viewModel.selectedTechnique.collectAsState()
    val caParams by viewModel.caParams.collectAsState()
    val cvParams by viewModel.cvParams.collectAsState()
    val measurementData by viewModel.measurementData.collectAsState()
    val currentLanguage = observeLanguage() // Observe language changes
    
    // Debug logging
    LaunchedEffect(measurementData.size) {
        if (measurementData.isNotEmpty()) {
            android.util.Log.d("MeasurementScreen", "Current data: ${measurementData.size} points")
        }
    }
    
    LaunchedEffect(measurementState) {
        android.util.Log.d("MeasurementScreen", "Measurement state: $measurementState")
        when (measurementState) {
            is MeasurementController.MeasurementState.Completed -> {
                val result = (measurementState as MeasurementController.MeasurementState.Completed).result
                android.util.Log.d("MeasurementScreen", "Measurement completed: ${result.dataPointCount} points")
            }
            else -> {}
        }
    }
    
    var showTechniqueDialog by remember { mutableStateOf(false) }
    
    val deviceInfo = when (connectionState) {
        is ConnectionState.Connected -> (connectionState as ConnectionState.Connected).deviceInfo
        else -> null
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { 
                    Column {
                        Text(Strings.measurementTitle())
                        deviceInfo?.let {
                            Text(
                                it.displayName,
                                style = MaterialTheme.typography.bodySmall
                            )
                        }
                    }
                },
                navigationIcon = {
                    IconButton(onClick = { viewModel.disconnect() }) {
                        Icon(Icons.Default.ArrowBack, Strings.disconnect())
                    }
                },
                actions = {
                    IconButton(onClick = { viewModel.clearData() }) {
                        Icon(Icons.Default.Delete, Strings.clearHistory())
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        },
        bottomBar = {
            Surface(
                tonalElevation = 3.dp,
                shadowElevation = 8.dp
            ) {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(16.dp),
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    when (measurementState) {
                        is MeasurementController.MeasurementState.Idle,
                        is MeasurementController.MeasurementState.Completed,
                        is MeasurementController.MeasurementState.Error -> {
                            Button(
                                onClick = { viewModel.startMeasurement() },
                                modifier = Modifier.weight(1f)
                            ) {
                                Icon(Icons.Default.PlayArrow, null)
                                Spacer(Modifier.width(8.dp))
                                Text(Strings.startMeasurement())
                            }
                        }
                        is MeasurementController.MeasurementState.Running -> {
                            Button(
                                onClick = { viewModel.stopMeasurement() },
                                modifier = Modifier.weight(1f),
                                colors = ButtonDefaults.buttonColors(
                                    containerColor = MaterialTheme.colorScheme.error
                                )
                            ) {
                                Icon(Icons.Default.Stop, null)
                                Spacer(Modifier.width(8.dp))
                                Text(Strings.stopMeasurement())
                            }
                        }
                    }
                    
                    if (measurementState is MeasurementController.MeasurementState.Completed) {
                        Button(
                            onClick = onMeasurementComplete,
                            modifier = Modifier.weight(1f)
                        ) {
                            Icon(Icons.Default.ShowChart, null)
                            Spacer(Modifier.width(8.dp))
                            Text(Strings.viewGraph())
                        }
                    }
                }
            }
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .verticalScroll(rememberScrollState())
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            // Technique Selection
            Card(
                modifier = Modifier.fillMaxWidth(),
                onClick = { showTechniqueDialog = true }
            ) {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(16.dp),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Column {
                        Text(
                            Strings.selectTechnique(),
                            style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                        Text(
                            selectedTechnique.displayName,
                            style = MaterialTheme.typography.titleMedium,
                            fontWeight = FontWeight.Bold
                        )
                    }
                    Icon(Icons.Default.ExpandMore, null)
                }
            }
            
            // Measurement Status
            MeasurementStatusCard(measurementState)
            
            // Parameters
            when (selectedTechnique) {
                MeasurementTechnique.CHRONOAMPEROMETRY -> {
                    ChronoamperometryParameters(
                        params = caParams,
                        onParamsChange = { potential, duration, interval ->
                            viewModel.updateCAParams(potential, duration, interval)
                        }
                    )
                }
                MeasurementTechnique.CYCLIC_VOLTAMMETRY -> {
                    CyclicVoltammetryParameters(
                        params = cvParams,
                        onParamsChange = { start, v1, v2, scanRate, cycles ->
                            viewModel.updateCVParams(start, v1, v2, scanRate, cycles)
                        }
                    )
                }
                else -> {
                    // Generic parameter card for other techniques
                    Card(modifier = Modifier.fillMaxWidth()) {
                        Column(modifier = Modifier.padding(16.dp)) {
                            Text(
                                "Parameters",
                                style = MaterialTheme.typography.titleMedium,
                                fontWeight = FontWeight.Bold
                            )
                            Spacer(Modifier.height(8.dp))
                            Text(
                                "Technique: ${selectedTechnique.displayName}",
                                style = MaterialTheme.typography.bodyMedium
                            )
                            Text(
                                "Using default parameters for this technique",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.padding(top = 4.dp)
                            )
                        }
                    }
                }
            }
        }
    }
    
    // Technique Selection Dialog
    if (showTechniqueDialog) {
        TechniqueSelectionDialog(
            currentTechnique = selectedTechnique,
            onTechniqueSelected = { 
                viewModel.setTechnique(it)
                showTechniqueDialog = false
            },
            onDismiss = { showTechniqueDialog = false }
        )
    }
}

@Composable
fun MeasurementStatusCard(state: MeasurementController.MeasurementState) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(
            containerColor = when (state) {
                is MeasurementController.MeasurementState.Running -> 
                    MaterialTheme.colorScheme.secondaryContainer
                is MeasurementController.MeasurementState.Completed -> 
                    MaterialTheme.colorScheme.tertiaryContainer
                is MeasurementController.MeasurementState.Error -> 
                    MaterialTheme.colorScheme.errorContainer
                else -> MaterialTheme.colorScheme.surfaceVariant
            }
        )
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp)
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Icon(
                    imageVector = when (state) {
                        is MeasurementController.MeasurementState.Running -> Icons.Default.HourglassEmpty
                        is MeasurementController.MeasurementState.Completed -> Icons.Default.CheckCircle
                        is MeasurementController.MeasurementState.Error -> Icons.Default.Error
                        else -> Icons.Default.Info
                    },
                    contentDescription = null,
                    modifier = Modifier.size(24.dp)
                )
                Text(
                    when (state) {
                        is MeasurementController.MeasurementState.Running -> "Measuring..."
                        is MeasurementController.MeasurementState.Completed -> "Measurement Complete"
                        is MeasurementController.MeasurementState.Error -> "Error"
                        else -> "Ready"
                    },
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.Bold
                )
            }
            
            when (state) {
                is MeasurementController.MeasurementState.Running -> {
                    Spacer(modifier = Modifier.height(12.dp))
                    LinearProgressIndicator(
                        progress = state.progress / 100f,
                        modifier = Modifier.fillMaxWidth()
                    )
                    Spacer(modifier = Modifier.height(8.dp))
                    Text(
                        "${state.progress}%",
                        style = MaterialTheme.typography.bodyMedium
                    )
                }
                is MeasurementController.MeasurementState.Completed -> {
                    Spacer(modifier = Modifier.height(8.dp))
                    Text(
                        "${state.result.dataPointCount} data points collected",
                        style = MaterialTheme.typography.bodyMedium
                    )
                }
                is MeasurementController.MeasurementState.Error -> {
                    Spacer(modifier = Modifier.height(8.dp))
                    Text(
                        state.message,
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.error
                    )
                }
                else -> {}
            }
        }
    }
}

@Composable
fun ChronoamperometryParameters(
    params: com.palmsens.bloodmeasurement.app.data.MeasurementParameters.ChronoamperometryParams,
    onParamsChange: (Double?, Double?, Double?) -> Unit
) {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Text(
                "Parameters",
                style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.Bold
            )
            
            ParameterField(
                label = "Potential (V)",
                value = params.potential,
                onValueChange = { onParamsChange(it, null, null) }
            )
            
            ParameterField(
                label = "Duration (s)",
                value = params.duration,
                onValueChange = { onParamsChange(null, it, null) }
            )
            
            ParameterField(
                label = "Interval (s)",
                value = params.interval,
                onValueChange = { onParamsChange(null, null, it) }
            )
        }
    }
}

@Composable
fun CyclicVoltammetryParameters(
    params: com.palmsens.bloodmeasurement.app.data.MeasurementParameters.CyclicVoltammetryParams,
    onParamsChange: (Double?, Double?, Double?, Double?, Int?) -> Unit
) {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            Text(
                "Parameters",
                style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.Bold
            )
            
            ParameterField(
                label = "Start Potential (V)",
                value = params.startPotential,
                onValueChange = { onParamsChange(it, null, null, null, null) }
            )
            
            ParameterField(
                label = "Vertex 1 (V)",
                value = params.vertex1,
                onValueChange = { onParamsChange(null, it, null, null, null) }
            )
            
            ParameterField(
                label = "Vertex 2 (V)",
                value = params.vertex2,
                onValueChange = { onParamsChange(null, null, it, null, null) }
            )
            
            ParameterField(
                label = "Scan Rate (V/s)",
                value = params.scanRate,
                onValueChange = { onParamsChange(null, null, null, it, null) }
            )
            
            OutlinedTextField(
                value = params.cycles.toString(),
                onValueChange = { text ->
                    text.toIntOrNull()?.let { cycles ->
                        onParamsChange(null, null, null, null, cycles)
                    }
                },
                label = { Text("Cycles") },
                modifier = Modifier.fillMaxWidth()
            )
        }
    }
}

@Composable
fun ParameterField(
    label: String,
    value: Double,
    onValueChange: (Double?) -> Unit
) {
    var text by remember(value) { mutableStateOf(value.toString()) }
    
    OutlinedTextField(
        value = text,
        onValueChange = { 
            text = it
            it.toDoubleOrNull()?.let(onValueChange)
        },
        label = { Text(label) },
        modifier = Modifier.fillMaxWidth()
    )
}

@Composable
fun TechniqueSelectionDialog(
    currentTechnique: MeasurementTechnique,
    onTechniqueSelected: (MeasurementTechnique) -> Unit,
    onDismiss: () -> Unit
) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("Select Technique") },
        text = {
            // ใช้ LazyColumn เพื่อให้เลื่อนได้
            LazyColumn(
                modifier = Modifier.heightIn(max = 400.dp),
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                // แสดงครบทั้ง 12 เทคนิค
                items(MeasurementTechnique.values().toList()) { technique ->
                    @OptIn(ExperimentalMaterial3Api::class)
                    Card(
                        onClick = { onTechniqueSelected(technique) },
                        colors = CardDefaults.cardColors(
                            containerColor = if (technique == currentTechnique)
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
                            Text(technique.displayName)
                            if (technique == currentTechnique) {
                                Icon(Icons.Default.Check, null)
                            }
                        }
                    }
                }
            }
        },
        confirmButton = {
            TextButton(onClick = onDismiss) {
                Text("Cancel")
            }
        }
    )
}
