// PalmSens Web App - JavaScript

const API_BASE = '';
let chart = null;
let isConnected = false;
let isMeasuring = false;
let currentPage = 'connection';

// Page Navigation
function navigateTo(pageName) {
    // Hide all pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });
    
    // Show selected page
    const targetPage = document.getElementById(`page-${pageName}`);
    if (targetPage) {
        targetPage.classList.add('active');
    }
    
    // Update navigation buttons
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    const activeNav = document.querySelector(`.nav-item[data-page="${pageName}"]`);
    if (activeNav) {
        activeNav.classList.add('active');
    }
    
    currentPage = pageName;
    
    // Trigger page-specific actions
    if (pageName === 'graph' && chart) {
        chart.update();
    }
}

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    console.log('PalmSens Web App initialized');
    checkStatus();
    loadTechniques();
    
    // Initialize custom select
    initCustomSelect();
    
    // Start on connection page
    navigateTo('connection');
});

// Initialize custom select dropdown
function initCustomSelect() {
    const customSelect = document.getElementById('customTechniqueSelect');
    const trigger = customSelect?.querySelector('.custom-select-trigger');
    const options = customSelect?.querySelectorAll('.custom-option');
    const hiddenInput = document.getElementById('technique');
    const selectedText = customSelect?.querySelector('.selected-text');
    
    if (!customSelect || !trigger || !options || !hiddenInput) return;
    
    // Toggle dropdown
    trigger.addEventListener('click', (e) => {
        e.stopPropagation();
        customSelect.classList.toggle('open');
    });
    
    // Select option
    options.forEach(option => {
        option.addEventListener('click', () => {
            const value = option.dataset.value;
            const title = option.querySelector('.option-title').textContent;
            const icon = option.querySelector('.option-icon').textContent;
            
            // Update selected state
            options.forEach(opt => opt.classList.remove('selected'));
            option.classList.add('selected');
            
            // Update trigger text
            selectedText.textContent = `${icon} ${title}`;
            
            // Update hidden input
            hiddenInput.value = value;
            
            // Close dropdown
            customSelect.classList.remove('open');
            
            // Trigger change event
            updateParameters();
        });
    });
    
    // Close on outside click
    document.addEventListener('click', (e) => {
        if (!customSelect.contains(e.target)) {
            customSelect.classList.remove('open');
        }
    });
}

// Check connection status
async function checkStatus() {
    try {
        const response = await fetch(`${API_BASE}/api/status`);
        const data = await response.json();
        
        updateStatusUI(data);
    } catch (error) {
        console.error('Status check failed:', error);
    }
}

// Update status UI
function updateStatusUI(status) {
    const statusBadge = document.getElementById('statusBadge');
    const statusText = document.getElementById('statusText');
    const dot = statusBadge ? statusBadge.querySelector('.status-dot') : null;
    
    if (status.connected) {
        if (dot) dot.className = 'status-dot ' + (status.measuring ? 'measuring' : 'online');
        if (statusText) statusText.textContent = status.measuring ? 'กำลังวัดค่า...' : 'เชื่อมต่อแล้ว';
        isConnected = true;
        
        // Update connection status text
        const connectionStatus = document.getElementById('connectionStatus');
        if (connectionStatus) {
            connectionStatus.textContent = 'เชื่อมต่อสำเร็จ';
            connectionStatus.style.color = 'var(--success-color)';
        }
        
        // Update buttons
        const btnConnect = document.getElementById('btnConnect');
        const btnDisconnect = document.getElementById('btnDisconnect');
        if (btnConnect) btnConnect.disabled = true;
        if (btnDisconnect) btnDisconnect.disabled = false;
        
        // Show device info
        if (status.device_info) {
            const deviceInfo = document.getElementById('deviceInfo');
            if (deviceInfo) deviceInfo.style.display = 'block';
            
            const deviceName = document.getElementById('deviceName');
            const deviceMode = document.getElementById('deviceMode');
            if (deviceName) deviceName.textContent = status.device_info.model || 'Mock Device';
            if (deviceMode) deviceMode.textContent = status.mode === 'mock' ? 'โหมดทดสอบ' : 'เครื่องจริง';
        }
    } else {
        if (dot) dot.className = 'status-dot offline';
        if (statusText) statusText.textContent = 'ไม่ได้เชื่อมต่อ';
        isConnected = false;
        
        const connectionStatus = document.getElementById('connectionStatus');
        if (connectionStatus) {
            connectionStatus.textContent = 'รอการเชื่อมต่อ';
            connectionStatus.style.color = 'var(--text-secondary)';
        }
        
        const btnConnect = document.getElementById('btnConnect');
        const btnDisconnect = document.getElementById('btnDisconnect');
        if (btnConnect) btnConnect.disabled = false;
        if (btnDisconnect) btnDisconnect.disabled = true;
        
        const deviceInfo = document.getElementById('deviceInfo');
        if (deviceInfo) deviceInfo.style.display = 'none';
    }
}

// Load techniques
async function loadTechniques() {
    try {
        const response = await fetch(`${API_BASE}/api/techniques`);
        const techniques = await response.json();
        
        const select = document.getElementById('technique');
        select.innerHTML = '';
        
        techniques.forEach(tech => {
            const option = document.createElement('option');
            option.value = tech.id;
            option.textContent = `${tech.name} - ${tech.description}`;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Failed to load techniques:', error);
    }
}

// Connect device
async function connectDevice() {
    const btn = document.getElementById('btnConnect');
    btn.disabled = true;
    btn.textContent = 'กำลังเชื่อมต่อ...';
    
    try {
        const response = await fetch(`${API_BASE}/api/connect`, {
            method: 'POST'
        });
        const data = await response.json();
        
        if (data.status === 'success') {
            showNotification(data.message, 'success');
            await checkStatus();
            
            // Auto navigate to measurement page
            setTimeout(() => navigateTo('measurement'), 800);
        } else {
            showNotification(data.message, 'error');
            btn.disabled = false;
            btn.textContent = 'เชื่อมต่อเครื่อง (Mock)';
        }
    } catch (error) {
        showNotification('เกิดข้อผิดพลาดในการเชื่อมต่อ', 'error');
        btn.disabled = false;
        btn.textContent = 'เชื่อมต่อเครื่อง (Mock)';
    }
}

// Disconnect device
async function disconnectDevice() {
    try {
        const response = await fetch(`${API_BASE}/api/disconnect`, {
            method: 'POST'
        });
        const data = await response.json();
        
        showNotification(data.message, 'success');
        await checkStatus();
    } catch (error) {
        showNotification('เกิดข้อผิดพลาดในการตัดการเชื่อมต่อ', 'error');
    }
}

// Update parameters based on technique
function updateParameters() {
    const technique = document.getElementById('technique').value;
    const container = document.getElementById('parametersContainer');
    
    // For now, show same parameters (can be customized per technique)
    // You can expand this to show different parameters for each technique
}

// Start measurement
async function startMeasurement() {
    if (!isConnected) {
        showNotification('กรุณาเชื่อมต่อเครื่องก่อน', 'error');
        return;
    }
    
    const btn = document.getElementById('btnStartMeasurement');
    const loading = document.getElementById('loadingIndicator');
    
    btn.disabled = true;
    loading.style.display = 'block';
    isMeasuring = true;
    
    const technique = document.getElementById('technique').value;
    const parameters = {
        potential: parseFloat(document.getElementById('potential').value),
        duration: parseFloat(document.getElementById('duration').value),
        interval: parseFloat(document.getElementById('interval').value)
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/measurement/start`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                technique: technique,
                parameters: parameters
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showNotification(`${data.message} (${data.data_points} จุดข้อมูล)`, 'success');
            
            // Load and display data
            await loadData();
            await loadStatistics();
            
            // Show stats preview in measurement page
            showStatsPreview(data);
            
            // Auto navigate to graph page
            setTimeout(() => navigateTo('graph'), 1000);
        } else {
            showNotification(data.message, 'error');
        }
    } catch (error) {
        showNotification('เกิดข้อผิดพลาดในการวัดค่า', 'error');
    } finally {
        btn.disabled = false;
        loading.style.display = 'none';
        isMeasuring = false;
    }
}

// Show stats preview
function showStatsPreview(data) {
    const preview = document.getElementById('statsPreview');
    if (!preview) return;
    
    preview.style.display = 'block';
    
    // Get stats from latest data
    fetch(`${API_BASE}/api/data/statistics`)
        .then(res => res.json())
        .then(stats => {
            const previewMax = document.getElementById('previewMax');
            const previewMin = document.getElementById('previewMin');
            const previewAvg = document.getElementById('previewAvg');
            
            if (previewMax) previewMax.textContent = stats.max_current?.toFixed(3) || '-';
            if (previewMin) previewMin.textContent = stats.min_current?.toFixed(3) || '-';
            if (previewAvg) previewAvg.textContent = stats.mean_current?.toFixed(3) || '-';
        })
        .catch(err => console.error('Failed to load stats preview:', err));
}

// Load and plot data
async function loadData() {
    try {
        const response = await fetch(`${API_BASE}/api/data/latest`);
        const result = await response.json();
        
        if (result.status === 'success') {
            plotData(result.data);
        }
    } catch (error) {
        console.error('Failed to load data:', error);
    }
}

// Plot data with Chart.js
function plotData(data) {
    const ctx = document.getElementById('measurementChart').getContext('2d');
    
    if (chart) {
        chart.destroy();
    }
    
    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.time,
            datasets: [{
                label: 'Current (A)',
                data: data.current,
                borderColor: '#2563eb',
                backgroundColor: 'rgba(37, 99, 235, 0.1)',
                borderWidth: 2,
                pointRadius: 0,
                tension: 0.1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                },
                title: {
                    display: true,
                    text: 'Measurement Results'
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time (s)'
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Current (A)'
                    }
                }
            }
        }
    });
}

// Load statistics
async function loadStatistics() {
    try {
        const response = await fetch(`${API_BASE}/api/data/statistics`);
        const result = await response.json();
        
        if (result.status === 'success') {
            displayStatistics(result.statistics);
        }
    } catch (error) {
        console.error('Failed to load statistics:', error);
    }
}

// Display statistics
function displayStatistics(stats) {
    const grid = document.getElementById('statsGrid');
    grid.innerHTML = '';
    
    const statsToShow = [
        { label: 'ค่าเฉลี่ย', key: 'mean', unit: 'A' },
        { label: 'สูงสุด', key: 'max', unit: 'A' },
        { label: 'ต่ำสุด', key: 'min', unit: 'A' },
        { label: 'ส่วนเบี่ยงเบน', key: 'std', unit: 'A' }
    ];
    
    statsToShow.forEach(stat => {
        if (stats[stat.key] !== undefined) {
            const card = document.createElement('div');
            card.className = 'stat-card';
            card.innerHTML = `
                <div class="label">${stat.label}</div>
                <div class="value">${stats[stat.key].toExponential(3)}</div>
                <div class="unit">${stat.unit}</div>
            `;
            grid.appendChild(card);
        }
    });
}

// Export data
async function exportData() {
    const filename = prompt('ชื่อไฟล์:', 'measurement_' + new Date().toISOString().slice(0, 10));
    if (!filename) return;
    
    try {
        const response = await fetch(`${API_BASE}/api/data/export`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ filename: filename })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showNotification(data.message, 'success');
        } else {
            showNotification(data.message, 'error');
        }
    } catch (error) {
        showNotification('เกิดข้อผิดพลาดในการส่งออกข้อมูล', 'error');
    }
}

// Clear data
function clearData() {
    if (confirm('ต้องการลบข้อมูลทั้งหมด?')) {
        const statsPreview = document.getElementById('statsPreview');
        if (statsPreview) statsPreview.style.display = 'none';
        
        const statsGrid = document.getElementById('statsGrid');
        if (statsGrid) statsGrid.innerHTML = '';
        
        if (chart) {
            chart.destroy();
            chart = null;
        }
        
        showNotification('ลบข้อมูลแล้ว', 'success');
    }
}

// Save to local storage
function saveLocal() {
    try {
        const data = {
            timestamp: new Date().toISOString(),
            technique: document.getElementById('technique')?.value,
            parameters: {
                potential: document.getElementById('potential')?.value,
                duration: document.getElementById('duration')?.value,
                interval: document.getElementById('interval')?.value
            }
        };
        
        // Get existing history
        let history = JSON.parse(localStorage.getItem('measurementHistory') || '[]');
        history.unshift(data);
        
        // Keep only last 10 measurements
        history = history.slice(0, 10);
        
        localStorage.setItem('measurementHistory', JSON.stringify(history));
        showNotification('บันทึกข้อมูลในเครื่องแล้ว', 'success');
        
        // Update history list
        updateHistoryList();
    } catch (error) {
        showNotification('ไม่สามารถบันทึกข้อมูลได้', 'error');
    }
}

// Update history list
function updateHistoryList() {
    const historyList = document.getElementById('historyList');
    if (!historyList) return;
    
    try {
        const history = JSON.parse(localStorage.getItem('measurementHistory') || '[]');
        
        if (history.length === 0) {
            historyList.innerHTML = '<p class="empty-state">ยังไม่มีข้อมูล</p>';
            return;
        }
        
        historyList.innerHTML = history.map((item, index) => `
            <div class="history-item">
                <div class="history-header">
                    <strong>${item.technique || 'N/A'}</strong>
                    <span class="history-date">${new Date(item.timestamp).toLocaleString('th-TH')}</span>
                </div>
                <div class="history-params">
                    แรงดัน: ${item.parameters?.potential}V | 
                    เวลา: ${item.parameters?.duration}s
                </div>
            </div>
        `).join('');
    } catch (error) {
        historyList.innerHTML = '<p class="empty-state">เกิดข้อผิดพลาด</p>';
    }
}

// Show notification
function showNotification(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) {
        console.warn('Toast container not found, using alert');
        alert(message);
        return;
    }
    
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    // Determine title based on type
    const titles = {
        success: 'สำเร็จ',
        error: 'ข้อผิดพลาด',
        warning: 'คำเตือน',
        info: 'แจ้งเตือน'
    };
    
    toast.innerHTML = `
        <div class="toast-icon"></div>
        <div class="toast-content">
            <div class="toast-title">${titles[type] || 'แจ้งเตือน'}</div>
            <div class="toast-message">${message}</div>
        </div>
        <button class="toast-close" onclick="this.parentElement.remove()">×</button>
    `;
    
    container.appendChild(toast);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        if (toast.parentElement) {
            toast.style.animation = 'fadeOut 0.3s ease';
            setTimeout(() => toast.remove(), 300);
        }
    }, 3000);
}

// Auto-refresh status every 5 seconds
setInterval(checkStatus, 5000);
