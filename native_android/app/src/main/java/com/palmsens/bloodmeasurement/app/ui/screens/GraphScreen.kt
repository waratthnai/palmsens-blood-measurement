package com.palmsens.bloodmeasurement.app.ui.screens

import android.graphics.Color
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import com.github.mikephil.charting.charts.LineChart
import com.github.mikephil.charting.components.XAxis
import com.github.mikephil.charting.data.Entry
import com.github.mikephil.charting.data.LineData
import com.github.mikephil.charting.data.LineDataSet
import com.palmsens.bloodmeasurement.app.data.DataPoint
import com.palmsens.bloodmeasurement.app.measurement.MeasurementController
import com.palmsens.bloodmeasurement.app.util.Strings
import com.palmsens.bloodmeasurement.app.util.observeLanguage
import com.palmsens.bloodmeasurement.app.viewmodel.MainViewModel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun GraphScreen(
    viewModel: MainViewModel,
    onBack: () -> Unit
) {
    val measurementData by viewModel.measurementData.collectAsState()
    val measurementState by viewModel.measurementState.collectAsState()
    val measurementHistory by viewModel.measurementHistory.collectAsState()
    val currentLanguage = observeLanguage()
    
    // Debug logging
    LaunchedEffect(measurementData.size) {
        android.util.Log.d("GraphScreen", "Data points: ${measurementData.size}")
        if (measurementData.isNotEmpty()) {
            android.util.Log.d("GraphScreen", "First point: ${measurementData.first()}")
            android.util.Log.d("GraphScreen", "Last point: ${measurementData.last()}")
        }
    }
    
    LaunchedEffect(measurementHistory.size) {
        android.util.Log.d("GraphScreen", "History count: ${measurementHistory.size}")
    }
    
    // Use latest measurement from history if current data is empty
    val displayData = remember(measurementData, measurementHistory) {
        if (measurementData.isNotEmpty()) {
            android.util.Log.d("GraphScreen", "Using current data: ${measurementData.size} points")
            measurementData
        } else if (measurementHistory.isNotEmpty()) {
            android.util.Log.d("GraphScreen", "Using history data: ${measurementHistory.first().dataPointCount} points")
            measurementHistory.first().dataPoints
        } else {
            android.util.Log.d("GraphScreen", "No data available")
            emptyList()
        }
    }
    
    val statistics = remember(displayData) {
        if (displayData.isNotEmpty()) {
            calculateStatistics(displayData)
        } else null
    }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(Strings.graphTitle()) },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.Default.ArrowBack, if (currentLanguage == com.palmsens.bloodmeasurement.app.util.LocalizationManager.Language.THAI) "กลับ" else "Back")
                    }
                },
                actions = {
                    IconButton(onClick = { /* TODO: Export data */ }) {
                        Icon(Icons.Default.FileDownload, Strings.exportData())
                    }
                    IconButton(onClick = { /* TODO: Share */ }) {
                        Icon(Icons.Default.Share, if (currentLanguage == com.palmsens.bloodmeasurement.app.util.LocalizationManager.Language.THAI) "แชร์" else "Share")
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
        ) {
            // Chart
            Card(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(1f)
                    .padding(16.dp)
            ) {
                if (displayData.isNotEmpty()) {
                    android.util.Log.d("GraphScreen", "Rendering chart with ${displayData.size} points")
                    MeasurementChart(
                        dataPoints = displayData,
                        isRealtime = measurementState is MeasurementController.MeasurementState.Running
                    )
                } else {
                    Box(
                        modifier = Modifier.fillMaxSize(),
                        contentAlignment = androidx.compose.ui.Alignment.Center
                    ) {
                        Column(
                            horizontalAlignment = androidx.compose.ui.Alignment.CenterHorizontally,
                            modifier = Modifier.padding(32.dp)
                        ) {
                            Icon(
                                Icons.Default.ShowChart,
                                contentDescription = null,
                                modifier = Modifier.size(64.dp),
                                tint = MaterialTheme.colorScheme.outline
                            )
                            Spacer(Modifier.height(16.dp))
                            Text(
                                if (currentLanguage == com.palmsens.bloodmeasurement.app.util.LocalizationManager.Language.THAI)
                                    "ยังไม่มีข้อมูลการวัด"
                                else
                                    "No measurement data",
                                style = MaterialTheme.typography.titleMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                            Spacer(Modifier.height(8.dp))
                            Text(
                                if (currentLanguage == com.palmsens.bloodmeasurement.app.util.LocalizationManager.Language.THAI)
                                    "กรุณาเริ่มการวัดก่อน"
                                else
                                    "Please start a measurement first",
                                style = MaterialTheme.typography.bodyMedium,
                                color = MaterialTheme.colorScheme.onSurfaceVariant
                            )
                        }
                    }
                }
            }
            
            // Statistics
            if (statistics != null) {
                StatisticsCard(statistics, modifier = Modifier.padding(16.dp))
            }
        }
    }
}

@Composable
fun MeasurementChart(
    dataPoints: List<DataPoint>,
    isRealtime: Boolean
) {
    AndroidView(
        factory = { context ->
            LineChart(context).apply {
                description.isEnabled = true
                description.text = "Current vs Time"
                description.textSize = 12f
                
                setTouchEnabled(true)
                isDragEnabled = true
                setScaleEnabled(true)
                setPinchZoom(true)
                setDrawGridBackground(false)
                
                // X Axis
                xAxis.position = XAxis.XAxisPosition.BOTTOM
                xAxis.textSize = 10f
                xAxis.textColor = Color.GRAY
                xAxis.setDrawGridLines(true)
                xAxis.setDrawAxisLine(true)
                
                // Left Y Axis (Current)
                axisLeft.textSize = 10f
                axisLeft.textColor = Color.GRAY
                axisLeft.setDrawGridLines(true)
                axisLeft.setDrawAxisLine(true)
                axisLeft.setDrawZeroLine(true)
                
                // Right Y Axis (disabled)
                axisRight.isEnabled = false
                
                // Legend
                legend.isEnabled = true
                legend.textSize = 12f
                legend.textColor = Color.BLACK
                
                setNoDataText("Waiting for measurement data...")
                setNoDataTextColor(Color.GRAY)
            }
        },
        update = { chart ->
            val entries = dataPoints.map { point ->
                Entry(point.time.toFloat(), point.current.toFloat())
            }
            
            val dataSet = LineDataSet(entries, "Current (A)").apply {
                color = Color.rgb(0, 108, 81) // Primary color
                lineWidth = 2f
                setDrawCircles(dataPoints.size < 100) // Only show points if not too many
                circleRadius = 3f
                setCircleColor(Color.rgb(0, 108, 81))
                setDrawValues(false)
                mode = LineDataSet.Mode.LINEAR
                setDrawFilled(false)
            }
            
            chart.data = LineData(dataSet)
            
            if (isRealtime) {
                chart.notifyDataSetChanged()
                chart.moveViewToX(entries.lastOrNull()?.x ?: 0f)
            } else {
                chart.fitScreen()
            }
            
            chart.invalidate()
        },
        modifier = Modifier.fillMaxSize()
    )
}

@Composable
fun StatisticsCard(
    stats: Map<String, Double>,
    modifier: Modifier = Modifier
) {
    Card(
        modifier = modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(
            containerColor = MaterialTheme.colorScheme.secondaryContainer
        )
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Text(
                "Statistics",
                style = MaterialTheme.typography.titleMedium,
                fontWeight = androidx.compose.ui.text.font.FontWeight.Bold
            )
            
            Divider()
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                StatItem("Mean", formatCurrent(stats["mean"] ?: 0.0))
                StatItem("Std Dev", formatCurrent(stats["stdDev"] ?: 0.0))
            }
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                StatItem("Min", formatCurrent(stats["min"] ?: 0.0))
                StatItem("Max", formatCurrent(stats["max"] ?: 0.0))
            }
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                StatItem("Median", formatCurrent(stats["median"] ?: 0.0))
                StatItem("Points", stats["count"]?.toInt().toString())
            }
        }
    }
}

@Composable
fun StatItem(label: String, value: String) {
    Column {
        Text(
            label,
            style = MaterialTheme.typography.labelSmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
        Text(
            value,
            style = MaterialTheme.typography.bodyLarge,
            fontWeight = androidx.compose.ui.text.font.FontWeight.Bold
        )
    }
}

private fun calculateStatistics(dataPoints: List<DataPoint>): Map<String, Double> {
    if (dataPoints.isEmpty()) return emptyMap()
    
    val currents = dataPoints.map { it.current }
    val mean = currents.average()
    val variance = currents.map { (it - mean) * (it - mean) }.average()
    val stdDev = kotlin.math.sqrt(variance)
    val sorted = currents.sorted()
    val median = if (sorted.size % 2 == 0) {
        (sorted[sorted.size / 2 - 1] + sorted[sorted.size / 2]) / 2
    } else {
        sorted[sorted.size / 2]
    }
    
    return mapOf(
        "mean" to mean,
        "stdDev" to stdDev,
        "min" to (currents.minOrNull() ?: 0.0),
        "max" to (currents.maxOrNull() ?: 0.0),
        "median" to median,
        "count" to dataPoints.size.toDouble()
    )
}

private fun formatCurrent(value: Double): String {
    return when {
        kotlin.math.abs(value) >= 1e-3 -> "%.3f mA".format(value * 1000)
        kotlin.math.abs(value) >= 1e-6 -> "%.3f µA".format(value * 1_000_000)
        kotlin.math.abs(value) >= 1e-9 -> "%.3f nA".format(value * 1_000_000_000)
        else -> "%.3e A".format(value)
    }
}
