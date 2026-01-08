package com.palmsens.bloodmeasurement.app.data

/**
 * Data class representing a single measurement data point
 */
data class DataPoint(
    val time: Double,      // Time in seconds
    val current: Double,   // Current in Amperes
    val potential: Double = 0.0  // Potential in Volts (optional)
)

/**
 * Measurement result with metadata
 */
data class MeasurementResult(
    val dataPoints: List<DataPoint>,
    val technique: MeasurementTechnique,
    val startTime: Long,
    val endTime: Long,
    val parameters: Map<String, Any>
) {
    val duration: Long get() = endTime - startTime
    val dataPointCount: Int get() = dataPoints.size
    
    fun getStatistics(): MeasurementStatistics {
        val currents = dataPoints.map { it.current }
        return MeasurementStatistics(
            mean = currents.average(),
            stdDev = calculateStdDev(currents),
            min = currents.minOrNull() ?: 0.0,
            max = currents.maxOrNull() ?: 0.0,
            median = calculateMedian(currents)
        )
    }
    
    private fun calculateStdDev(values: List<Double>): Double {
        val mean = values.average()
        val variance = values.map { (it - mean) * (it - mean) }.average()
        return kotlin.math.sqrt(variance)
    }
    
    private fun calculateMedian(values: List<Double>): Double {
        val sorted = values.sorted()
        val size = sorted.size
        return if (size % 2 == 0) {
            (sorted[size / 2 - 1] + sorted[size / 2]) / 2
        } else {
            sorted[size / 2]
        }
    }
}

/**
 * Statistical summary of measurement data
 */
data class MeasurementStatistics(
    val mean: Double,
    val stdDev: Double,
    val min: Double,
    val max: Double,
    val median: Double
)

/**
 * Supported measurement techniques
 */
enum class MeasurementTechnique(val displayName: String) {
    CHRONOAMPEROMETRY("Chronoamperometry"),
    CYCLIC_VOLTAMMETRY("Cyclic Voltammetry"),
    LINEAR_SWEEP("Linear Sweep Voltammetry"),
    DIFFERENTIAL_PULSE("Differential Pulse Voltammetry"),
    SQUARE_WAVE("Square Wave Voltammetry"),
    NORMAL_PULSE("Normal Pulse Voltammetry"),
    AC_VOLTAMMETRY("AC Voltammetry"),
    POTENTIOMETRY("Potentiometry"),
    OPEN_CIRCUIT("Open Circuit Potentiometry"),
    PULSED_AMPEROMETRIC("Pulsed Amperometric Detection"),
    FAST_AMPEROMETRY("Fast Amperometry"),
    IMPEDANCE_SPECTROSCOPY("Impedance Spectroscopy");
    
    companion object {
        fun fromString(name: String): MeasurementTechnique? {
            return values().find { 
                it.name.equals(name, ignoreCase = true) || 
                it.displayName.equals(name, ignoreCase = true) 
            }
        }
    }
}

/**
 * Measurement parameters for different techniques
 */
sealed class MeasurementParameters {
    data class ChronoamperometryParams(
        val potential: Double = 0.5,  // V
        val duration: Double = 10.0,  // seconds
        val interval: Double = 0.1    // seconds
    ) : MeasurementParameters()
    
    data class CyclicVoltammetryParams(
        val startPotential: Double = -0.5,  // V
        val vertex1: Double = 0.5,          // V
        val vertex2: Double = -0.5,         // V
        val scanRate: Double = 0.1,         // V/s
        val cycles: Int = 1
    ) : MeasurementParameters()
    
    data class LinearSweepParams(
        val startPotential: Double = -0.5,  // V
        val endPotential: Double = 0.5,     // V
        val scanRate: Double = 0.1          // V/s
    ) : MeasurementParameters()
    
    data class DifferentialPulseParams(
        val startPotential: Double = -0.5,  // V
        val endPotential: Double = 0.5,     // V
        val stepPotential: Double = 0.005,  // V
        val pulseAmplitude: Double = 0.05,  // V
        val pulseTime: Double = 0.05        // s
    ) : MeasurementParameters()
    
    data class SquareWaveParams(
        val startPotential: Double = -0.5,  // V
        val endPotential: Double = 0.5,     // V
        val stepPotential: Double = 0.005,  // V
        val amplitude: Double = 0.025,      // V
        val frequency: Double = 25.0        // Hz
    ) : MeasurementParameters()
    
    data class NormalPulseParams(
        val startPotential: Double = -0.5,  // V
        val endPotential: Double = 0.5,     // V
        val stepPotential: Double = 0.005,  // V
        val pulseAmplitude: Double = 0.05,  // V
        val pulseTime: Double = 0.05        // s
    ) : MeasurementParameters()
    
    data class ACVoltammetryParams(
        val startPotential: Double = -0.5,  // V
        val endPotential: Double = 0.5,     // V
        val scanRate: Double = 0.1,         // V/s
        val amplitude: Double = 0.01,       // V
        val frequency: Double = 10.0        // Hz
    ) : MeasurementParameters()
    
    data class PotentiometryParams(
        val duration: Double = 60.0,        // seconds
        val interval: Double = 1.0          // seconds
    ) : MeasurementParameters()
    
    data class OpenCircuitParams(
        val duration: Double = 60.0,        // seconds
        val interval: Double = 1.0          // seconds
    ) : MeasurementParameters()
    
    data class PulsedAmperometricParams(
        val potential1: Double = 0.7,       // V
        val potential2: Double = -0.3,      // V
        val time1: Double = 0.2,            // s
        val time2: Double = 0.4,            // s
        val duration: Double = 120.0        // seconds
    ) : MeasurementParameters()
    
    data class FastAmperometryParams(
        val potential: Double = 0.5,        // V
        val duration: Double = 10.0,        // seconds
        val interval: Double = 0.001        // seconds (1ms)
    ) : MeasurementParameters()
    
    data class ImpedanceSpectroscopyParams(
        val startFrequency: Double = 0.1,   // Hz
        val endFrequency: Double = 100000.0,// Hz
        val amplitude: Double = 0.01,       // V
        val dcPotential: Double = 0.0       // V
    ) : MeasurementParameters()
}
