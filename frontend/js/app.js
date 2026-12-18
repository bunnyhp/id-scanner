// API Configuration
const API_BASE_URL = 'http://localhost:8000/api/v1';
let authToken = localStorage.getItem('authToken');
let currentUser = null;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
    setupFileUpload();
});

// Authentication
async function checkAuth() {
    if (authToken) {
        try {
            const response = await fetch(`${API_BASE_URL}/auth/me`, {
                headers: {
                    'Authorization': `Bearer ${authToken}`
                }
            });
            if (response.ok) {
                currentUser = await response.json();
                showMainApp();
            } else {
                logout();
            }
        } catch (error) {
            console.error('Auth check failed:', error);
            logout();
        }
    } else {
        showLogin();
    }
}

async function handleLogin(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const username = formData.get('username');
    const password = formData.get('password');
    
    showLoading();
    
    try {
        const formDataEncoded = new URLSearchParams();
        formDataEncoded.append('username', username);
        formDataEncoded.append('password', password);
        
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: formDataEncoded
        });
        
        const data = await response.json();
        
        if (response.ok) {
            authToken = data.access_token;
            localStorage.setItem('authToken', authToken);
            await checkAuth();
            hideLoading();
        } else {
            showError('loginError', data.detail || 'Login failed');
            hideLoading();
        }
    } catch (error) {
        showError('loginError', 'Connection error. Please check if the server is running.');
        hideLoading();
    }
}

function logout() {
    authToken = null;
    localStorage.removeItem('authToken');
    currentUser = null;
    showLogin();
}

function showLogin() {
    document.getElementById('loginSection').style.display = 'flex';
    document.getElementById('mainApp').style.display = 'none';
    document.getElementById('userInfo').style.display = 'none';
}

function showMainApp() {
    document.getElementById('loginSection').style.display = 'none';
    document.getElementById('mainApp').style.display = 'block';
    document.getElementById('userInfo').style.display = 'flex';
    document.getElementById('username').textContent = currentUser?.username || 'User';
    
    // Show admin tab if user is superuser
    if (currentUser?.is_superuser) {
        document.getElementById('adminTab').style.display = 'block';
    }
    
    // Load initial data
    loadGuests();
    loadBlacklist();
    loadSecurityEvents();
    if (currentUser?.is_superuser) {
        loadAdminStats();
    }
}

// Tab Navigation
function showTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.nav-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(`${tabName}Tab`).classList.add('active');
    event.target.classList.add('active');
}

// File Upload
function setupFileUpload() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#2563eb';
    });
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = '#e2e8f0';
    });
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#e2e8f0';
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFile(files[0]);
        }
    });
}

function handleFileSelect(event) {
    const file = event.target.files[0];
    if (file) {
        handleFile(file);
    }
}

function handleFile(file) {
    if (!file.type.startsWith('image/')) {
        alert('Please select an image file');
        return;
    }
    
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('previewImage').src = e.target.result;
        document.getElementById('uploadArea').style.display = 'none';
        document.getElementById('previewArea').style.display = 'block';
        window.selectedFile = file;
    };
    reader.readAsDataURL(file);
}

function resetScan() {
    document.getElementById('uploadArea').style.display = 'block';
    document.getElementById('previewArea').style.display = 'none';
    document.getElementById('scanResults').style.display = 'none';
    document.getElementById('fileInput').value = '';
    window.selectedFile = null;
}

async function processScan() {
    if (!window.selectedFile) {
        alert('Please select a file first');
        return;
    }
    
    showLoading();
    
    const formData = new FormData();
    formData.append('file', window.selectedFile);
    formData.append('scan_type', 'check_in');
    
    try {
        const response = await fetch(`${API_BASE_URL}/scan/upload`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${authToken}`
            },
            body: formData
        });
        
        const data = await response.json();
        hideLoading();
        
        if (response.ok) {
            displayScanResults(data);
        } else {
            alert('Scan failed: ' + (data.detail || 'Unknown error'));
        }
    } catch (error) {
        hideLoading();
        alert('Error processing scan: ' + error.message);
    }
}

function displayScanResults(data) {
    const resultsDiv = document.getElementById('scanResults');
    resultsDiv.style.display = 'block';
    
    const ocrData = data.ocr_data || {};
    const statusClass = `status-${data.verification_status}`;
    
    resultsDiv.innerHTML = `
        <h3>Scan Results</h3>
        <div class="result-item">
            <span class="result-label">Verification Status:</span>
            <span class="status-badge ${statusClass}">${data.verification_status.toUpperCase()}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Confidence Score:</span>
            <span class="result-value">${(data.verification_score * 100).toFixed(1)}%</span>
        </div>
        <div class="result-item">
            <span class="result-label">Name:</span>
            <span class="result-value">${ocrData.name || 'N/A'}</span>
        </div>
        <div class="result-item">
            <span class="result-label">ID Number:</span>
            <span class="result-value">${ocrData.id_number || 'N/A'}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Date of Birth:</span>
            <span class="result-value">${ocrData.date_of_birth || 'N/A'}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Nationality:</span>
            <span class="result-value">${ocrData.nationality || 'N/A'}</span>
        </div>
        ${data.security_flags && data.security_flags.length > 0 ? `
            <div class="result-item">
                <span class="result-label">Security Flags:</span>
                <span class="result-value" style="color: var(--danger-color);">
                    ${data.security_flags.join(', ')}
                </span>
            </div>
        ` : ''}
        ${data.guest ? `
            <div class="result-item">
                <span class="result-label">Guest ID:</span>
                <span class="result-value">${data.guest.id}</span>
            </div>
            <div class="result-item">
                <span class="result-label">Blacklisted:</span>
                <span class="result-value">${data.guest.is_blacklisted ? 'Yes' : 'No'}</span>
            </div>
        ` : ''}
    `;
    
    // Refresh guests list
    loadGuests();
}

// Guests Management
async function loadGuests() {
    try {
        const response = await fetch(`${API_BASE_URL}/guests`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const guests = await response.json();
            displayGuests(guests);
        }
    } catch (error) {
        console.error('Error loading guests:', error);
    }
}

function displayGuests(guests) {
    const tbody = document.getElementById('guestsTableBody');
    if (guests.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5">No guests found</td></tr>';
        return;
    }
    
    tbody.innerHTML = guests.map(guest => `
        <tr>
            <td>${guest.first_name} ${guest.last_name}</td>
            <td>${guest.id_number}</td>
            <td>${guest.nationality || 'N/A'}</td>
            <td>
                <span class="status-badge ${guest.is_blacklisted ? 'status-rejected' : 'status-approved'}">
                    ${guest.is_blacklisted ? 'Blacklisted' : 'Active'}
                </span>
            </td>
            <td>
                <button class="btn btn-secondary" onclick="viewGuest(${guest.id})">
                    <i class="fas fa-eye"></i> View
                </button>
            </td>
        </tr>
    `).join('');
}

function searchGuests() {
    // Implement search functionality
    loadGuests();
}

function viewGuest(guestId) {
    // Implement guest view
    alert('Guest details view - Coming soon');
}

// Blacklist Management
async function loadBlacklist() {
    try {
        const response = await fetch(`${API_BASE_URL}/blacklist?active_only=true`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const entries = await response.json();
            displayBlacklist(entries);
        }
    } catch (error) {
        console.error('Error loading blacklist:', error);
    }
}

function displayBlacklist(entries) {
    const tbody = document.getElementById('blacklistTableBody');
    if (entries.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5">No blacklist entries</td></tr>';
        return;
    }
    
    tbody.innerHTML = entries.map(entry => `
        <tr>
            <td>${entry.guest_id}</td>
            <td>${entry.reason}</td>
            <td>
                <span class="status-badge status-rejected">${entry.severity}</span>
            </td>
            <td>${entry.source}</td>
            <td>
                <button class="btn btn-danger" onclick="removeFromBlacklist(${entry.guest_id})">
                    <i class="fas fa-trash"></i> Remove
                </button>
            </td>
        </tr>
    `).join('');
}

async function removeFromBlacklist(guestId) {
    if (!confirm('Are you sure you want to remove this guest from the blacklist?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/blacklist/${guestId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            loadBlacklist();
            loadGuests();
        } else {
            alert('Failed to remove from blacklist');
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

function searchBlacklist() {
    loadBlacklist();
}

// Security Events
async function loadSecurityEvents() {
    try {
        const response = await fetch(`${API_BASE_URL}/security/events?limit=50`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const events = await response.json();
            displaySecurityEvents(events);
        }
    } catch (error) {
        console.error('Error loading security events:', error);
    }
}

function displaySecurityEvents(events) {
    const container = document.getElementById('securityEvents');
    if (events.length === 0) {
        container.innerHTML = '<p>No security events</p>';
        return;
    }
    
    container.innerHTML = events.map(event => `
        <div class="event-item severity-${event.severity}">
            <div class="event-header">
                <span class="event-type">${event.event_type}</span>
                <span class="event-time">${new Date(event.created_at).toLocaleString()}</span>
            </div>
            <div class="event-description">${event.description}</div>
        </div>
    `).join('');
}

// Admin Stats
async function loadAdminStats() {
    if (!currentUser?.is_superuser) return;
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/stats`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const stats = await response.json();
            document.getElementById('statTotalGuests').textContent = stats.total_guests;
            document.getElementById('statBlacklisted').textContent = stats.blacklisted_guests;
            document.getElementById('statTotalScans').textContent = stats.total_scans;
            document.getElementById('statApproved').textContent = stats.approved_scans;
            document.getElementById('statRejected').textContent = stats.rejected_scans;
            document.getElementById('statEvents').textContent = stats.total_security_events;
        }
    } catch (error) {
        console.error('Error loading admin stats:', error);
    }
}

// Utility Functions
function showLoading() {
    document.getElementById('loadingOverlay').style.display = 'flex';
}

function hideLoading() {
    document.getElementById('loadingOverlay').style.display = 'none';
}

function showError(elementId, message) {
    const errorDiv = document.getElementById(elementId);
    errorDiv.textContent = message;
    errorDiv.classList.add('show');
    setTimeout(() => {
        errorDiv.classList.remove('show');
    }, 5000);
}

