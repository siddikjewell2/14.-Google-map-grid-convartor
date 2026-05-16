// Initialize map centered on Bangladesh
const map = L.map('map').setView([23.6850, 90.3563], 7);

// Add OpenStreetMap tile layer
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

let gridLayer = L.layerGroup().addTo(map);
let currentGridLevel = '1';

// Update grid based on zoom
map.on('zoomend moveend', updateGrid);

// Grid level selector
document.getElementById('grid-level').addEventListener('change', (e) => {
    currentGridLevel = e.target.value;
    updateGrid();
});

// Save grid button
document.getElementById('save-grid').addEventListener('click', () => {
    const bounds = map.getBounds();
    const zoom = map.getZoom();
    const gridLines = generateGridLines(bounds, zoom);
    exportGridData(gridLines, currentGridLevel);
});

function updateGrid() {
    gridLayer.clearLayers();
    
    const bounds = map.getBounds();
    const zoom = map.getZoom();
    const gridLines = generateGridLines(bounds, zoom);
    
    gridLines.forEach(line => {
        L.polyline(line.points, {
            color: '#000000',
            weight: 0.5,
            opacity: 0.7
        }).addTo(gridLayer);
        
        // Add coordinate label at midpoint
        const midLat = (line.points[0][0] + line.points[1][0]) / 2;
        const midLon = (line.points[0][1] + line.points[1][1]) / 2;
        
        L.marker([midLat, midLon], {
            icon: L.divIcon({
                html: `<div class="grid-label">${line.coord.toFixed(6)}°</div>`,
                className: 'grid-label-icon'
            })
        }).addTo(gridLayer);
    });
}

// Show grid reference on mouse move
map.on('mousemove', (e) => {
    const gridRef = getGridReference(e.latlng.lat, e.latlng.lng);
    document.getElementById('current-grid').innerText = `Grid: ${gridRef}`;
});

// Initial grid
updateGrid();