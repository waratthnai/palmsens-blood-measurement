package com.palmsens.bloodmeasurement.app.util

import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

/**
 * Localization Manager for Thai/English language support
 */
object LocalizationManager {
    
    enum class Language {
        THAI, ENGLISH
    }
    
    private val _currentLanguage = MutableStateFlow(Language.THAI)
    val currentLanguage: StateFlow<Language> = _currentLanguage.asStateFlow()
    
    fun setLanguage(language: Language) {
        _currentLanguage.value = language
    }
    
    fun toggleLanguage() {
        _currentLanguage.value = if (_currentLanguage.value == Language.THAI) {
            Language.ENGLISH
        } else {
            Language.THAI
        }
    }
}

/**
 * Localized strings
 */
object Strings {
    
    // Use observable language (updated approach)
    private fun getCurrentLanguage(): LocalizationManager.Language {
        return LocalizationManager.currentLanguage.value
    }
    
    // Bottom Navigation
    fun navConnect() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เชื่อมต่อ"
        LocalizationManager.Language.ENGLISH -> "Connect"
    }
    
    fun navMeasurement() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "การวัด"
        LocalizationManager.Language.ENGLISH -> "Measure"
    }
    
    fun navGraph() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กราฟ"
        LocalizationManager.Language.ENGLISH -> "Graph"
    }
    
    fun navData() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ข้อมูล"
        LocalizationManager.Language.ENGLISH -> "Data"
    }
    
    // Device List Screen
    fun deviceListTitle() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เชื่อมต่ออุปกรณ์"
        LocalizationManager.Language.ENGLISH -> "Device Connection"
    }
    
    fun statusDisconnected() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ไม่ได้เชื่อมต่อ"
        LocalizationManager.Language.ENGLISH -> "Disconnected"
    }
    
    fun statusConnecting() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กำลังเชื่อมต่อ..."
        LocalizationManager.Language.ENGLISH -> "Connecting..."
    }
    
    fun statusConnected() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เชื่อมต่อแล้ว"
        LocalizationManager.Language.ENGLISH -> "Connected"
    }
    
    fun statusError() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เกิดข้อผิดพลาด"
        LocalizationManager.Language.ENGLISH -> "Error"
    }
    
    fun autoScanning() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "Auto-scanning..."
        LocalizationManager.Language.ENGLISH -> "Auto-scanning..."
    }
    
    fun disconnect() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ยกเลิกการเชื่อมต่อ"
        LocalizationManager.Language.ENGLISH -> "Disconnect"
    }
    
    fun devicesFound() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "พบอุปกรณ์"
        LocalizationManager.Language.ENGLISH -> "Devices Found"
    }
    
    fun tapToConnect() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "แตะเพื่อเชื่อมต่อ"
        LocalizationManager.Language.ENGLISH -> "Tap to Connect"
    }
    
    fun helperConnected() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เชื่อมต่อสำเร็จ! กดแท็บ \"การวัด\" ด้านล่าง"
        LocalizationManager.Language.ENGLISH -> "Connected! Tap \"Measure\" tab below"
    }
    
    fun helperDevicesFound() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กดที่อุปกรณ์เพื่อเชื่อมต่อ"
        LocalizationManager.Language.ENGLISH -> "Tap device to connect"
    }
    
    fun helperScanning() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กำลังค้นหาอุปกรณ์ USB อัตโนมัติ..."
        LocalizationManager.Language.ENGLISH -> "Searching for USB devices..."
    }
    
    // Measurement Screen
    fun measurementTitle() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ตั้งค่าการวัด"
        LocalizationManager.Language.ENGLISH -> "Measurement Setup"
    }
    
    fun selectTechnique() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เลือกเทคนิคการวัด"
        LocalizationManager.Language.ENGLISH -> "Select Technique"
    }
    
    fun chronoamperometry() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "Chronoamperometry (CA)"
        LocalizationManager.Language.ENGLISH -> "Chronoamperometry (CA)"
    }
    
    fun cyclicVoltammetry() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "Cyclic Voltammetry (CV)"
        LocalizationManager.Language.ENGLISH -> "Cyclic Voltammetry (CV)"
    }
    
    fun parameters() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "พารามิเตอร์"
        LocalizationManager.Language.ENGLISH -> "Parameters"
    }
    
    fun potential() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ศักย์ไฟฟ้า (V)"
        LocalizationManager.Language.ENGLISH -> "Potential (V)"
    }
    
    fun duration() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ระยะเวลา (วินาที)"
        LocalizationManager.Language.ENGLISH -> "Duration (seconds)"
    }
    
    fun interval() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ช่วงเวลา (วินาที)"
        LocalizationManager.Language.ENGLISH -> "Interval (seconds)"
    }
    
    fun startPotential() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ศักย์เริ่มต้น (V)"
        LocalizationManager.Language.ENGLISH -> "Start Potential (V)"
    }
    
    fun vertex1() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "จุดสูงสุด (V)"
        LocalizationManager.Language.ENGLISH -> "Vertex 1 (V)"
    }
    
    fun vertex2() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "จุดต่ำสุด (V)"
        LocalizationManager.Language.ENGLISH -> "Vertex 2 (V)"
    }
    
    fun scanRate() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "อัตราสแกน (V/s)"
        LocalizationManager.Language.ENGLISH -> "Scan Rate (V/s)"
    }
    
    fun cycles() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "จำนวนรอบ"
        LocalizationManager.Language.ENGLISH -> "Number of Cycles"
    }
    
    fun startMeasurement() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เริ่มการวัด"
        LocalizationManager.Language.ENGLISH -> "Start Measurement"
    }
    
    fun stopMeasurement() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "หยุดการวัด"
        LocalizationManager.Language.ENGLISH -> "Stop Measurement"
    }
    
    fun measuring() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กำลังวัด..."
        LocalizationManager.Language.ENGLISH -> "Measuring..."
    }
    
    fun measurementComplete() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "วัดเสร็จสิ้น"
        LocalizationManager.Language.ENGLISH -> "Measurement Complete"
    }
    
    fun viewGraph() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ดูกราฟ"
        LocalizationManager.Language.ENGLISH -> "View Graph"
    }
    
    // Graph Screen
    fun graphTitle() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กราฟผลการวัด"
        LocalizationManager.Language.ENGLISH -> "Measurement Graph"
    }
    
    fun current() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กระแสไฟฟ้า (A)"
        LocalizationManager.Language.ENGLISH -> "Current (A)"
    }
    
    fun time() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "เวลา (วินาที)"
        LocalizationManager.Language.ENGLISH -> "Time (seconds)"
    }
    
    fun noData() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ไม่มีข้อมูล"
        LocalizationManager.Language.ENGLISH -> "No Data"
    }
    
    fun noDataMessage() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กรุณาทำการวัดก่อน"
        LocalizationManager.Language.ENGLISH -> "Please perform a measurement first"
    }
    
    // Data Screen
    fun dataTitle() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ข้อมูลและส่งออก"
        LocalizationManager.Language.ENGLISH -> "Data & Export"
    }
    
    fun exportData() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ส่งออกข้อมูล"
        LocalizationManager.Language.ENGLISH -> "Export Data"
    }
    
    fun exportCsv() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ส่งออก CSV"
        LocalizationManager.Language.ENGLISH -> "Export CSV"
    }
    
    fun exportJson() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ส่งออก JSON"
        LocalizationManager.Language.ENGLISH -> "Export JSON"
    }
    
    fun measurementHistory() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ประวัติการวัด"
        LocalizationManager.Language.ENGLISH -> "Measurement History"
    }
    
    fun clearHistory() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ล้างประวัติ"
        LocalizationManager.Language.ENGLISH -> "Clear History"
    }
    
    fun noHistory() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ไม่มีประวัติการวัด"
        LocalizationManager.Language.ENGLISH -> "No measurement history"
    }
    
    // Common
    fun appName() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ระบบวัดค่าเลือด"
        LocalizationManager.Language.ENGLISH -> "Blood Measurement System"
    }
    
    fun ok() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ตกลง"
        LocalizationManager.Language.ENGLISH -> "OK"
    }
    
    fun cancel() = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "ยกเลิก"
        LocalizationManager.Language.ENGLISH -> "Cancel"
    }
    
    fun connectingTo(deviceName: String) = when (getCurrentLanguage()) {
        LocalizationManager.Language.THAI -> "กำลังเชื่อมต่อกับ $deviceName"
        LocalizationManager.Language.ENGLISH -> "Connecting to $deviceName"
    }
}

/**
 * Composable function to observe language changes
 */
@Composable
fun observeLanguage(): LocalizationManager.Language {
    val language by LocalizationManager.currentLanguage.collectAsState()
    return language
}
