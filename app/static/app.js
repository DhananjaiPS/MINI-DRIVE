document.addEventListener('DOMContentLoaded', () => {
    // Navigation
    const navItems = document.querySelectorAll('.nav-item');
    const sections = document.querySelectorAll('.view-section');

    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = item.getAttribute('data-target');
            
            // Update active states
            navItems.forEach(n => n.classList.remove('active'));
            item.classList.add('active');
            
            sections.forEach(s => s.classList.remove('active'));
            document.getElementById(targetId).classList.add('active');

            if(targetId === 'dashboard') {
                loadDashboardData();
            }
        });
    });

    // File Upload Logic
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const fileNameDisplay = document.getElementById('selected-file-name');
    const uploadBtn = document.getElementById('upload-btn');
    const statusMessage = document.getElementById('upload-status');
    
    let selectedFile = null;

    // Drag and drop events
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
    });

    dropZone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    });

    fileInput.addEventListener('change', function() {
        handleFiles(this.files);
    });

    function handleFiles(files) {
        if (files.length > 0) {
            selectedFile = files[0];
            const validTypes = ['text/csv', 'application/json'];
            
            // Basic extension check if mime type is missing
            const isCsv = selectedFile.name.toLowerCase().endsWith('.csv');
            const isJson = selectedFile.name.toLowerCase().endsWith('.json');
            
            if (validTypes.includes(selectedFile.type) || isCsv || isJson) {
                fileNameDisplay.innerHTML = `<i class="fa-solid fa-file-check"></i> Selected: ${selectedFile.name} (${(selectedFile.size / 1024).toFixed(1)} KB)`;
                uploadBtn.disabled = false;
                statusMessage.className = 'status-message';
                statusMessage.innerHTML = '';
            } else {
                fileNameDisplay.innerHTML = '';
                uploadBtn.disabled = true;
                showStatus('Error: Only CSV or JSON files are supported.', 'error');
                selectedFile = null;
            }
        }
    }

    uploadBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

        // UI Loading state
        const originalBtnText = uploadBtn.innerHTML;
        uploadBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Uploading & Processing...';
        uploadBtn.disabled = true;
        showStatus('Uploading to Google Cloud Storage & BigQuery...', 'success');

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const response = await fetch('/api/upload', {
                method: 'POST',
                body: formData
            });

            const result = await response.json();

            if (response.ok) {
                showStatus(`Success! File uploaded. GCS ID: ${result.id}`, 'success');
                fileNameDisplay.innerHTML = '';
                selectedFile = null;
                fileInput.value = '';
            } else {
                throw new Error(result.detail || 'Upload failed');
            }
        } catch (error) {
            showStatus(`Error: ${error.message}`, 'error');
            uploadBtn.disabled = false;
        } finally {
            uploadBtn.innerHTML = originalBtnText;
        }
    });

    function showStatus(message, type) {
        statusMessage.textContent = message;
        statusMessage.className = `status-message ${type}`;
    }

    // Load Dashboard Data
    async function loadDashboardData() {
        try {
            // Fetch BigQuery Analytics
            const analyticsRes = await fetch('/api/analytics');
            const analyticsData = await analyticsRes.json();
            
            // Fetch Postgres Files
            const filesRes = await fetch('/api/files');
            const filesData = await filesRes.json();

            updateMetrics(analyticsData, filesData);
            updateFilesTable(filesData);
            updateBQTable(analyticsData);

        } catch (error) {
            console.error("Error loading dashboard data:", error);
        }
    }

    function updateMetrics(analytics, files) {
        // Files count & Storage
        document.getElementById('total-files').textContent = files.length;
        
        const totalBytes = files.reduce((acc, f) => acc + (f.size || 0), 0);
        document.getElementById('total-storage').textContent = formatBytes(totalBytes);

        // BigQuery rows
        if(analytics.status === 'success' && analytics.summary) {
            document.getElementById('total-rows').textContent = analytics.summary.total_rows.toLocaleString();
        } else {
            document.getElementById('total-rows').textContent = '0';
        }
    }

    function updateFilesTable(files) {
        const tbody = document.querySelector('#files-table tbody');
        tbody.innerHTML = '';
        
        if (files.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center">No files uploaded yet.</td></tr>';
            return;
        }

        // Sort latest first
        files.sort((a, b) => new Date(b.upload_time) - new Date(a.upload_time)).slice(0, 10).forEach(file => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>#${file.id}</td>
                <td><i class="fa-solid fa-file-csv" style="color:var(--text-secondary); margin-right:8px;"></i>${file.filename}</td>
                <td>${formatBytes(file.size)}</td>
                <td>${new Date(file.upload_time).toLocaleString()}</td>
                <td><a href="/api/files/${file.id}/download" target="_blank"><i class="fa-solid fa-cloud-arrow-down"></i> Download</a></td>
            `;
            tbody.appendChild(tr);
        });
    }

    function updateBQTable(analytics) {
        const thead = document.querySelector('#bq-table select, #bq-table thead');
        const tbody = document.querySelector('#bq-table tbody');
        
        if(analytics.status === 'no_data' || !analytics.recent_data || analytics.recent_data.length === 0) {
            thead.innerHTML = '<tr><th>No data available in BigQuery yet.</th></tr>';
            tbody.innerHTML = '';
            return;
        }

        const data = analytics.recent_data;
        const columns = Object.keys(data[0]);
        
        // Headers
        thead.innerHTML = '<tr>' + columns.map(c => `<th>${c}</th>`).join('') + '</tr>';
        
        // Rows
        tbody.innerHTML = '';
        data.forEach(row => {
            const tr = document.createElement('tr');
            tr.innerHTML = columns.map(c => `<td>${row[c]}</td>`).join('');
            tbody.appendChild(tr);
        });
    }

    function formatBytes(bytes, decimals = 2) {
        if (!+bytes) return '0 Bytes';
        const k = 1024;
        const dm = decimals < 0 ? 0 : decimals;
        const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return `${parseFloat((bytes / Math.pow(k, i)).toFixed(dm))} ${sizes[i]}`;
    }

    // Initial Load
    loadDashboardData();
});
