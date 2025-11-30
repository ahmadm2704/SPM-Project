// API Base URL
const API_BASE = '/api';

// Global response storage
let allResponses = [];
let sessionStartTime = new Date().toISOString();

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeAgent();
    setupEventListeners();
    addExportButton();
    setInterval(updateAgentStatus, 30000); // Update every 30 seconds
});

/**
 * Initialize agent information on page load
 */
async function initializeAgent() {
    try {
        const response = await fetch(`${API_BASE}/agent/info`);
        const data = await response.json();
        
        document.getElementById('agent-id').textContent = data.agent_id || 'Unknown';
        updateAgentStatus();
    } catch (error) {
        console.error('Error initializing agent:', error);
    }
}

/**
 * Update agent health status
 */
async function updateAgentStatus() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        const health = await response.json();
        
        if (response.ok) {
            document.getElementById('status-indicator').style.background = '#27ae60';
            document.getElementById('status-text').textContent = 'Online';
            document.getElementById('agent-health').textContent = 'Healthy';
            document.getElementById('tasks-completed').textContent = health.tasks_completed || 0;
            document.getElementById('uptime').textContent = formatUptime(health.uptime_seconds || 0);
        } else {
            setStatusUnhealthy();
        }
    } catch (error) {
        console.error('Error updating status:', error);
        setStatusUnhealthy();
    }
}

/**
 * Set agent status to unhealthy
 */
function setStatusUnhealthy() {
    document.getElementById('status-indicator').style.background = '#e74c3c';
    document.getElementById('status-text').textContent = 'Offline';
    document.getElementById('agent-health').textContent = 'Unhealthy';
}

/**
 * Format uptime in readable format
 */
function formatUptime(seconds) {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    
    if (hours > 0) {
        return `${hours}h ${minutes}m ${secs}s`;
    } else if (minutes > 0) {
        return `${minutes}m ${secs}s`;
    } else {
        return `${secs}s`;
    }
}

/**
 * Setup event listeners for all forms
 */
function setupEventListeners() {
    // Comprehensive wellness report form
    document.getElementById('comprehensive-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        await handleComprehensiveReportSubmit();
    });

    // Recommendations form
    document.getElementById('recommendations-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        await handleRecommendationsSubmit();
    });

    // Weather analysis form
    document.getElementById('weather-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        await handleWeatherSubmit();
    });

    // Hydration form
    document.getElementById('hydration-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        await handleHydrationSubmit();
    });

    // Activity scheduling form
    document.getElementById('activity-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        await handleActivitySubmit();
    });

    // LTM refresh button
    document.getElementById('refresh-ltm').addEventListener('click', handleLTMRefresh);
}

/**
 * Handle comprehensive wellness report submission
 */
async function handleComprehensiveReportSubmit() {
    const location = document.getElementById('comp-location').value;
    const activity_level = document.getElementById('comp-activity-level').value;
    const temperature = parseInt(document.getElementById('comp-temperature').value);
    const activity_duration_mins = parseInt(document.getElementById('comp-duration').value);
    const activity_intensity = document.getElementById('comp-intensity').value;
    const activity_type = document.getElementById('comp-activity-type').value;

    const payload = {
        location,
        activity_level,
        temperature,
        activity_duration_mins,
        activity_intensity,
        activity_type,
        health_conditions: []
    };

    try {
        showLoading('comprehensive-result');
        const response = await fetch(`${API_BASE}/comprehensive-wellness-report`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        saveResponse('comprehensive_wellness_report', payload, data);
        displayComprehensiveReport(data);
    } catch (error) {
        showError('comprehensive-result', error.message);
    }
}

/**
 * Display comprehensive wellness report
 */
function displayComprehensiveReport(data) {
    const resultDiv = document.getElementById('comprehensive-result');
    
    if (!data.results) {
        resultDiv.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
        resultDiv.style.display = 'block';
        return;
    }

    const report = data.results;
    let html = `<h3>✨ Your Complete Wellness Report</h3>`;
    html += `<p style="color: var(--neutral-600); margin-bottom: 20px;">Generated for <strong>${report.location}</strong> • ${new Date(report.timestamp).toLocaleString()}</p>`;

    // 1. Recommendations Section
    if (report.sections.recommendations && report.sections.recommendations.results) {
        const recs = report.sections.recommendations.results.recommendations;
        if (recs) {
            html += `<div class="wellness-section">
                <h4>💡 Wellness Recommendations</h4>
                
                <div class="wellness-item">
                    <span class="wellness-label">💧 Hydration Daily Intake:</span>
                    <span class="wellness-value">${recs.hydration?.daily_intake_ml || 'N/A'} ml</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">💧 Hydration Frequency:</span>
                    <span class="wellness-value">${recs.hydration?.frequency || 'N/A'}</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">☀️ Recommended SPF:</span>
                    <span class="wellness-value">${recs.uv_protection?.recommended_spf || 'N/A'}</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">🏃 Activity Status:</span>
                    <span class="wellness-value">${recs.activity?.status || 'N/A'}</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">👕 Clothing Type:</span>
                    <span class="wellness-value">${recs.clothing?.type || 'N/A'}</span>
                </div>
            </div>`;
        }
    }

    // 2. Weather Section
    if (report.sections.weather && report.sections.weather.results) {
        const weather = report.sections.weather.results.weather_summary;
        const risks = report.sections.weather.results.risk_assessment;
        if (weather) {
            html += `<div class="wellness-section">
                <h4>🌤️ Weather Analysis</h4>
                
                <div class="wellness-item">
                    <span class="wellness-label">🌡️ Temperature:</span>
                    <span class="wellness-value">${weather.temperature}°C</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">☁️ Conditions:</span>
                    <span class="wellness-value">${weather.conditions || 'N/A'}</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">☀️ UV Index:</span>
                    <span class="wellness-value">${weather.uv_index || 'N/A'}</span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">💨 Humidity:</span>
                    <span class="wellness-value">${weather.humidity || 'N/A'}%</span>
                </div>`;
            
            if (risks) {
                html += `<div class="wellness-item">
                    <span class="wellness-label">⚠️ Dehydration Risk:</span>
                    <span class="wellness-value"><span class="status-badge ${risks.dehydration_risk === 'high' ? 'warning' : 'success'}">${risks.dehydration_risk}</span></span>
                </div>
                <div class="wellness-item">
                    <span class="wellness-label">🔥 Heat Illness Risk:</span>
                    <span class="wellness-value"><span class="status-badge ${risks.heat_illness_risk === 'high' ? 'danger' : 'success'}">${risks.heat_illness_risk}</span></span>
                </div>`;
            }
            html += `</div>`;
        }
    }

    // 3. Hydration Section
    if (report.sections.hydration && report.sections.hydration.results) {
        const hydration = report.sections.hydration.results;
        html += `<div class="wellness-section">
            <h4>💧 Hydration Needs</h4>
            
            <div class="wellness-item">
                <span class="wellness-label">💧 Total Needed:</span>
                <span class="wellness-value"><strong>${hydration.hydration_needed_ml || 'N/A'} ml</strong></span>
            </div>
            <div class="wellness-item">
                <span class="wellness-label">⏱️ Drinking Frequency:</span>
                <span class="wellness-value">${hydration.hydration_frequency || 'N/A'}</span>
            </div>
            <div class="wellness-item">
                <span class="wellness-label">🥤 Recommended Drink:</span>
                <span class="wellness-value">${hydration.drink_type || 'N/A'}</span>
            </div>
        </div>`;
    }

    // 4. Activity Section
    if (report.sections.activity && report.sections.activity.results) {
        const activity = report.sections.activity.results;
        html += `<div class="wellness-section">
            <h4>🎯 Activity Scheduling</h4>
            <div class="wellness-item">
                <span class="wellness-label">⏰ Best Times:</span>
                <span class="wellness-value">${activity.best_times?.join(', ') || 'N/A'}</span>
            </div>`;
        
        if (activity.avoid_times && activity.avoid_times.length > 0) {
            html += `<div class="wellness-item">
                <span class="wellness-label">⛔ Times to Avoid:</span>
                <span class="wellness-value" style="color: var(--danger-color);">${activity.avoid_times.join(', ')}</span>
            </div>`;
        }
        
        const recs = activity.recommendations || {};
        html += `<div class="wellness-item">
                <span class="wellness-label">⏱️ Duration:</span>
                <span class="wellness-value">${recs.duration || 'N/A'}</span>
            </div>
            <div class="wellness-item">
                <span class="wellness-label">💧 Hydration Strategy:</span>
                <span class="wellness-value">${recs.hydration_strategy || 'N/A'}</span>
            </div>
            <div class="wellness-item">
                <span class="wellness-label">☀️ Sun Protection:</span>
                <span class="wellness-value">${recs.sun_protection || 'N/A'}</span>
            </div>
        </div>`;
    }

    resultDiv.innerHTML = html;
    resultDiv.style.display = 'block';
}

/**
 * Handle recommendations form submission
 */
async function handleRecommendationsSubmit() {
    const location = document.getElementById('location').value;
    const activity_level = document.getElementById('activity-level').value;

    const payload = {
        location,
        activity_level,
        health_conditions: []
    };

    try {
        showLoading('recommendations-result');
        const response = await fetch(`${API_BASE}/recommendations`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        saveResponse('recommendations', payload, data);
        displayRecommendationsResult(data);
    } catch (error) {
        showError('recommendations-result', error.message);
    }
}

/**
 * Display recommendations result
 */
function displayRecommendationsResult(data) {
    const resultDiv = document.getElementById('recommendations-result');
    
    if (data.results && data.results.recommendations) {
        const recs = data.results.recommendations;
        let html = `<h3>✅ Wellness Recommendations</h3>`;
        
        html += `<div class="result-section">
            <h4>💧 Hydration</h4>
            <div class="result-item">
                <span class="result-key">Daily Intake:</span>
                <span class="result-value">${recs.hydration.daily_intake_ml} ml</span>
            </div>
            <div class="result-item">
                <span class="result-key">Frequency:</span>
                <span class="result-value">${recs.hydration.frequency}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Include Electrolytes:</span>
                <span class="result-value">${recs.hydration.include_electrolytes ? 'Yes' : 'No'}</span>
            </div>
        </div>`;

        html += `<div class="result-section">
            <h4>☀️ UV Protection</h4>
            <div class="result-item">
                <span class="result-key">Recommended SPF:</span>
                <span class="result-value">${recs.uv_protection.recommended_spf}</span>
            </div>
            <div class="result-item">
                <span class="result-key">UV Index:</span>
                <span class="result-value">${recs.uv_protection.uv_index} (${recs.uv_protection.severity})</span>
            </div>
        </div>`;

        html += `<div class="result-section">
            <h4>🏃 Activity</h4>
            <div class="result-item">
                <span class="result-key">Status:</span>
                <span class="result-value">${recs.activity.status}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Suggestion:</span>
                <span class="result-value">${recs.activity.suggestion}</span>
            </div>
        </div>`;

        html += `<div class="result-section">
            <h4>👕 Clothing</h4>
            <div class="result-item">
                <span class="result-key">Type:</span>
                <span class="result-value">${recs.clothing.type}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Material:</span>
                <span class="result-value">${recs.clothing.material}</span>
            </div>
        </div>`;

        resultDiv.innerHTML = html;
    } else {
        resultDiv.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    }
    
    resultDiv.style.display = 'block';
}

/**
 * Handle weather analysis form submission
 */
async function handleWeatherSubmit() {
    const location = document.getElementById('weather-location').value;
    const payload = { location };

    try {
        showLoading('weather-result');
        const response = await fetch(`${API_BASE}/analyze-weather`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        saveResponse('weather_analysis', payload, data);
        displayWeatherResult(data);
    } catch (error) {
        showError('weather-result', error.message);
    }
}

/**
 * Display weather analysis result
 */
function displayWeatherResult(data) {
    const resultDiv = document.getElementById('weather-result');
    
    if (data.results && data.results.weather_summary) {
        const weather = data.results.weather_summary;
        const risks = data.results.risk_assessment;
        
        let html = `<h3>🌤️ Weather Analysis</h3>`;
        
        html += `<div class="result-section">
            <h4>Current Conditions</h4>
            <div class="result-item">
                <span class="result-key">Temperature:</span>
                <span class="result-value">${weather.temperature}°C</span>
            </div>
            <div class="result-item">
                <span class="result-key">Conditions:</span>
                <span class="result-value">${weather.conditions}</span>
            </div>
            <div class="result-item">
                <span class="result-key">UV Index:</span>
                <span class="result-value">${weather.uv_index}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Humidity:</span>
                <span class="result-value">${weather.humidity}%</span>
            </div>
        </div>`;

        html += `<div class="result-section">
            <h4>⚠️ Risk Assessment</h4>
            <div class="result-item">
                <span class="result-key">Dehydration Risk:</span>
                <span class="result-value badge badge-${risks.dehydration_risk === 'high' ? 'warning' : 'success'}">${risks.dehydration_risk}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Heat Illness Risk:</span>
                <span class="result-value badge badge-${risks.heat_illness_risk === 'high' ? 'error' : 'success'}">${risks.heat_illness_risk}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Sun Damage Risk:</span>
                <span class="result-value badge badge-${risks.sun_damage_risk === 'high' ? 'warning' : 'success'}">${risks.sun_damage_risk}</span>
            </div>
        </div>`;
        
        resultDiv.innerHTML = html;
    } else {
        resultDiv.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    }
    
    resultDiv.style.display = 'block';
}

/**
 * Handle hydration check form submission
 */
async function handleHydrationSubmit() {
    const location = document.getElementById('hydration-location').value;
    const temperature = parseInt(document.getElementById('temperature').value);
    const activity_duration_mins = parseInt(document.getElementById('activity-duration').value);
    const activity_intensity = document.getElementById('intensity').value;

    const payload = {
        location,
        temperature,
        activity_duration_mins,
        activity_intensity
    };

    try {
        showLoading('hydration-result');
        const response = await fetch(`${API_BASE}/hydration-check`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        saveResponse('hydration_check', payload, data);
        displayHydrationResult(data);
    } catch (error) {
        showError('hydration-result', error.message);
    }
}

/**
 * Display hydration result
 */
function displayHydrationResult(data) {
    const resultDiv = document.getElementById('hydration-result');
    
    if (data.results) {
        const result = data.results;
        
        let html = `<h3>💧 Hydration Check</h3>`;
        html += `<div class="result-section">
            <div class="result-item">
                <span class="result-key">Total Hydration Needed:</span>
                <span class="result-value"><strong>${result.hydration_needed_ml} ml</strong></span>
            </div>
            <div class="result-item">
                <span class="result-key">Drinking Frequency:</span>
                <span class="result-value">${result.hydration_frequency}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Recommended Drink:</span>
                <span class="result-value">${result.drink_type}</span>
            </div>
        </div>`;
        
        resultDiv.innerHTML = html;
    } else {
        resultDiv.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    }
    
    resultDiv.style.display = 'block';
}

/**
 * Handle activity scheduling form submission
 */
async function handleActivitySubmit() {
    const location = document.getElementById('activity-location').value;
    const temperature = parseFloat(document.getElementById('activity-temperature').value);
    const activity_type = document.getElementById('activity-type').value;

    const payload = {
        location,
        temperature,
        activity_type
    };

    try {
        showLoading('activity-result');
        const response = await fetch(`${API_BASE}/schedule-activity`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        saveResponse('schedule_activity', payload, data);
        displayActivityResult(data);
    } catch (error) {
        showError('activity-result', error.message);
    }
}

/**
 * Display activity scheduling result
 */
function displayActivityResult(data) {
    const resultDiv = document.getElementById('activity-result');
    
    if (data.results) {
        const result = data.results;
        const recs = result.recommendations || {};
        
        let html = `<h3>📅 Activity Schedule</h3>`;
        
        html += `<div class="result-section">
            <h4>Best Times</h4>`;
        result.best_times.forEach(time => {
            html += `<div class="result-item"><span class="result-value">✓ ${time}</span></div>`;
        });
        html += `</div>`;

        if (result.avoid_times && result.avoid_times.length > 0) {
            html += `<div class="result-section">
                <h4>Times to Avoid</h4>`;
            result.avoid_times.forEach(time => {
                html += `<div class="result-item"><span class="result-value" style="color: #e74c3c;">✗ ${time}</span></div>`;
            });
            html += `</div>`;
        }

        html += `<div class="result-section">
            <h4>Recommendations</h4>
            <div class="result-item">
                <span class="result-key">Duration:</span>
                <span class="result-value">${recs.duration}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Hydration Strategy:</span>
                <span class="result-value">${recs.hydration_strategy}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Sun Protection:</span>
                <span class="result-value">${recs.sun_protection}</span>
            </div>
        </div>`;
        
        resultDiv.innerHTML = html;
    } else {
        resultDiv.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    }
    
    resultDiv.style.display = 'block';
}

/**
 * Handle LTM stats refresh
 */
async function handleLTMRefresh() {
    try {
        showLoading('ltm-stats');
        const response = await fetch(`${API_BASE}/ltm-stats`);
        const data = await response.json();

        saveResponse('ltm_stats', {}, data);

        const resultDiv = document.getElementById('ltm-stats');
        let html = `<h3>💾 Memory Statistics</h3>`;
        html += `<div class="result-section">
            <div class="result-item">
                <span class="result-key">Cached Items:</span>
                <span class="result-value">${data.cached_items}</span>
            </div>
            <div class="result-item">
                <span class="result-key">Total Size:</span>
                <span class="result-value">${data.total_size_kb} KB</span>
            </div>
            <div class="result-item">
                <span class="result-key">Storage Path:</span>
                <span class="result-value">${data.ltm_path}</span>
            </div>
        </div>`;

        resultDiv.innerHTML = html;
        resultDiv.style.display = 'block';
    } catch (error) {
        showError('ltm-stats', error.message);
    }
}

/**
 * Show loading state
 */
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    element.innerHTML = '<div class="loading"></div> Processing...';
    element.style.display = 'block';
}

/**
 * Show error message
 */
function showError(elementId, message) {
    const element = document.getElementById(elementId);
    element.innerHTML = `<h3>❌ Error</h3><p>${message}</p>`;
    element.classList.add('error');
    element.style.display = 'block';
}

/**
 * Save response to global storage
 */
function saveResponse(type, request, response) {
    const responseRecord = {
        timestamp: new Date().toISOString(),
        type: type,
        request: request,
        response: response
    };
    allResponses.push(responseRecord);
    console.log(`Response saved: ${type}`, responseRecord);
}

/**
 * Export all responses as JSON file
 */
function exportResponsesAsJSON() {
    const exportData = {
        session_info: {
            start_time: sessionStartTime,
            export_time: new Date().toISOString(),
            total_responses: allResponses.length
        },
        responses: allResponses
    };

    const dataStr = JSON.stringify(exportData, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `climate-wellness-responses-${new Date().getTime()}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}

/**
 * Add export button to the page
 */
function addExportButton() {
    const exportBtn = document.getElementById('export-responses-btn');
    if (exportBtn) {
        exportBtn.onclick = (e) => {
            e.preventDefault();
            if (allResponses.length === 0) {
                alert('No responses to export yet. Submit a request first!');
            } else {
                exportResponsesAsJSON();
                alert(`Exported ${allResponses.length} response(s) successfully!`);
            }
        };
    }
}