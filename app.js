// Global variables
let selectedFiles = [];

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const fileListItems = document.getElementById('fileListItems');
const convertBtn = document.getElementById('convertBtn');
const clearBtn = document.getElementById('clearBtn');
const uploadSection = document.getElementById('uploadSection');
const progressSection = document.getElementById('progressSection');
const resultsSection = document.getElementById('resultsSection');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const convertedCount = document.getElementById('convertedCount');
const convertedFiles = document.getElementById('convertedFiles');
const downloadAllBtn = document.getElementById('downloadAllBtn');
const newConversionBtn = document.getElementById('newConversionBtn');
const errorList = document.getElementById('errorList');
const errorItems = document.getElementById('errorItems');

// Event Listeners
uploadArea.addEventListener('click', () => fileInput.click());
uploadArea.addEventListener('dragover', handleDragOver);
uploadArea.addEventListener('dragleave', handleDragLeave);
uploadArea.addEventListener('drop', handleDrop);
fileInput.addEventListener('change', handleFileSelect);
convertBtn.addEventListener('click', convertFiles);
clearBtn.addEventListener('click', clearFiles);
downloadAllBtn.addEventListener('click', downloadAll);
newConversionBtn.addEventListener('click', resetApp);

// Drag and Drop Handlers
function handleDragOver(e) {
    e.preventDefault();
    uploadArea.classList.add('dragover');
}

function handleDragLeave(e) {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
}

function handleDrop(e) {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    
    const files = Array.from(e.dataTransfer.files);
    const pptxFiles = files.filter(file => 
        file.name.endsWith('.pptx') || file.name.endsWith('.ppt')
    );
    
    if (pptxFiles.length > 0) {
        addFiles(pptxFiles);
    } else {
        alert('Please drop PowerPoint files (.pptx or .ppt)');
    }
}

// File Selection Handler
function handleFileSelect(e) {
    const files = Array.from(e.target.files);
    addFiles(files);
}

// Add Files to List
function addFiles(files) {
    selectedFiles = [...selectedFiles, ...files];
    updateFileList();
}

// Update File List Display
function updateFileList() {
    if (selectedFiles.length === 0) {
        fileList.style.display = 'none';
        return;
    }
    
    fileList.style.display = 'block';
    fileListItems.innerHTML = '';
    
    selectedFiles.forEach((file, index) => {
        const li = document.createElement('li');
        li.textContent = file.name;
        li.classList.add('fade-in');
        fileListItems.appendChild(li);
    });
}

// Clear Files
function clearFiles() {
    selectedFiles = [];
    fileInput.value = '';
    updateFileList();
    
    // Clear session on server
    fetch('/clear')
        .then(response => response.json())
        .catch(error => console.error('Error clearing session:', error));
}

// Convert Files
async function convertFiles() {
    if (selectedFiles.length === 0) {
        alert('Please select files first');
        return;
    }
    
    // Show progress section
    uploadSection.style.display = 'none';
    progressSection.style.display = 'block';
    resultsSection.style.display = 'none';
    
    // Upload files
    progressText.textContent = 'Uploading files...';
    progressFill.style.width = '30%';
    
    const formData = new FormData();
    selectedFiles.forEach(file => {
        formData.append('files[]', file);
    });
    
    try {
        const uploadResponse = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        if (!uploadResponse.ok) {
            throw new Error('Upload failed');
        }
        
        // Convert files
        progressText.textContent = 'Converting presentations...';
        progressFill.style.width = '60%';
        
        const convertResponse = await fetch('/convert', {
            method: 'POST'
        });
        
        if (!convertResponse.ok) {
            throw new Error('Conversion failed');
        }
        
        const result = await convertResponse.json();
        
        // Show results
        progressText.textContent = 'Complete!';
        progressFill.style.width = '100%';
        
        setTimeout(() => {
            showResults(result);
        }, 500);
        
    } catch (error) {
        alert('Error: ' + error.message);
        resetApp();
    }
}

// Show Results
function showResults(result) {
    progressSection.style.display = 'none';
    resultsSection.style.display = 'block';
    resultsSection.classList.add('fade-in');
    
    convertedCount.textContent = result.count;
    
    // Display converted files
    convertedFiles.innerHTML = '';
    result.converted.forEach(filename => {
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item fade-in';
        
        const fileName = document.createElement('span');
        fileName.className = 'file-name';
        fileName.textContent = filename;
        
        const downloadBtn = document.createElement('button');
        downloadBtn.className = 'download-btn';
        downloadBtn.textContent = 'Download';
        downloadBtn.onclick = () => downloadFile(filename);
        
        fileItem.appendChild(fileName);
        fileItem.appendChild(downloadBtn);
        convertedFiles.appendChild(fileItem);
    });
    
    // Display errors if any
    if (result.errors && result.errors.length > 0) {
        errorList.style.display = 'block';
        errorItems.innerHTML = '';
        result.errors.forEach(error => {
            const li = document.createElement('li');
            li.textContent = error;
            errorItems.appendChild(li);
        });
    } else {
        errorList.style.display = 'none';
    }
}

// Download Single File
function downloadFile(filename) {
    window.location.href = `/download/${encodeURIComponent(filename)}`;
}

// Download All Files
function downloadAll() {
    window.location.href = '/download-all';
}

// Reset App
function resetApp() {
    clearFiles();
    uploadSection.style.display = 'block';
    progressSection.style.display = 'none';
    resultsSection.style.display = 'none';
    progressFill.style.width = '0%';
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('SMU 2024 Presentation Converter initialized');
});