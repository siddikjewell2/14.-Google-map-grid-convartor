// UTM Parameters for Bangladesh (Zone 45N, 46N)
const UTM_ZONE = 45;
const FALSE_EASTING = 500000;
const FALSE_NORTHING = 0;

// Convert Lat/Long to UTM
function latLonToUTM(lat, lon) {
    // Simplified conversion (for accurate one, use proj4js library)
    const k0 = 0.9996;
    const a = 6378137; // WGS84 ellipsoid
    const e = 0.081819191;
    
    const latRad = lat * Math.PI / 180;
    const lonRad = lon * Math.PI / 180;
    
    const lonOrigin = (UTM_ZONE - 1) * 6 - 180 + 3; // Central meridian
    const dLon = lonRad - (lonOrigin * Math.PI / 180);
    
    // UTM calculations (simplified)
    const N = a / Math.sqrt(1 - e * e * Math.sin(latRad) * Math.sin(latRad));
    const T = Math.tan(latRad) * Math.tan(latRad);
    const C = e * e * Math.cos(latRad) * Math.cos(latRad) / (1 - e * e);
    const A = dLon * Math.cos(latRad);
    
    const M = a * ((1 - e*e/4 - 3*e*e*e*e/64 - 5*e*e*e*e*e*e/256) * latRad
                   - (3*e*e/8 + 3*e*e*e*e/32 + 45*e*e*e*e*e*e/1024) * Math.sin(2*latRad)
                   + (15*e*e*e*e/256 + 45*e*e*e*e*e*e/1024) * Math.sin(4*latRad)
                   - (35*e*e*e*e*e*e/3072) * Math.sin(6*latRad));
    
    const x = k0 * N * (A + (1 - T + C) * A*A*A/6
                        + (5 - 18*T + T*T + 72*C - 58*e*e) * A*A*A*A*A/120) + FALSE_EASTING;
    const y = k0 * (M + N * Math.tan(latRad) * (A*A/2 + (5 - T + 9*C + 4*C*C) * A*A*A*A/24
                        + (61 - 58*T + T*T + 600*C - 330*e*e) * A*A*A*A*A*A/720)) + FALSE_NORTHING;
    
    return { easting: x, northing: y, zone: UTM_ZONE };
}

// Generate grid lines based on zoom level
function generateGridLines(bounds, zoomLevel) {
    const gridSize = calculateGridSize(zoomLevel);
    const lines = [];
    
    // Calculate start and end coordinates
    let startLat = Math.floor(bounds.getSouth() / gridSize.lat) * gridSize.lat;
    let startLon = Math.floor(bounds.getWest() / gridSize.lon) * gridSize.lon;
    
    // Latitude lines
    for (let lat = startLat; lat <= bounds.getNorth(); lat += gridSize.lat) {
        lines.push({
            type: 'lat',
            coord: lat,
            points: [
                [lat, bounds.getWest()],
                [lat, bounds.getEast()]
            ]
        });
    }
    
    // Longitude lines
    for (let lon = startLon; lon <= bounds.getEast(); lon += gridSize.lon) {
        lines.push({
            type: 'lon',
            coord: lon,
            points: [
                [bounds.getSouth(), lon],
                [bounds.getNorth(), lon]
            ]
        });
    }
    
    return lines;
}

// Calculate grid size based on zoom
function calculateGridSize(zoom) {
    if (zoom >= 15) return { lat: 0.00027778, lon: 0.00027778 }; // 1 second
    if (zoom >= 10) return { lat: 0.01666667, lon: 0.01666667 }; // 1 minute
    return { lat: 1, lon: 1 }; // 1 degree
}

// Get grid reference code (e.g., "45N 1234 5678")
function getGridReference(lat, lon) {
    const utm = latLonToUTM(lat, lon);
    const easting = Math.floor(utm.easting);
    const northing = Math.floor(utm.northing);
    return `GRID ${UTM_ZONE}N ${easting} ${northing}`;
}

// Export grid data to JSON file
function exportGridData(gridLines, level) {
    const data = {
        level: level,
        timestamp: new Date().toISOString(),
        grids: gridLines.map(line => ({
            coordinate: line.coord,
            type: line.type,
            bounds: line.points
        }))
    };
    
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `grid_data_${level}_${Date.now()}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}