#!/usr/bin/env python3
"""
Image Metadata Analyzer for Debian
Extracts ALL metadata from images: EXIF, GPS, Camera info
Author: CHETAN MALIK
GitHub: i have to edit it , after finishing GPS module. 
"""

import os
import json
import base64
import hashlib
from datetime import datetime
from pathlib import Path
from io import BytesIO

from flask import Flask, render_template, request, jsonify
from PIL import Image, ImageFile
from PIL.ExifTags import TAGS, GPSTAGS

# Flask setup
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
app.secret_key = os.urandom(24)

# Upload directory
UPLOAD_FOLDER = Path('uploads')
UPLOAD_FOLDER.mkdir(exist_ok=True)

# Allow loading truncated images
ImageFile.LOAD_TRUNCATED_IMAGES = True

class DebianImageAnalyzer:
    """Advanced image metadata extractor for Debian"""
    
    def __init__(self):
        self.image_formats = {
            '.jpg': 'JPEG',
            '.jpeg': 'JPEG',
            '.png': 'PNG',
            '.tiff': 'TIFF',
            '.tif': 'TIFF',
            '.webp': 'WEBP',
            '.bmp': 'BMP',
            '.gif': 'GIF',
            '.ico': 'ICO'
        }
    
    def analyze_image(self, filepath):
        """Main analysis function - extracts everything"""
        results = {
            'file_info': self.get_file_details(filepath),
            'image_properties': {},
            'exif_data': {},
            'gps_data': {},
            'camera_info': {},
            'security_issues': [],
            'preview': self.generate_preview(filepath)
        }
        
        try:
            with Image.open(filepath) as img:
                # Basic image properties
                results['image_properties'] = self.get_image_properties(img)
                
                # Extract EXIF data
                exif_result = self.extract_exif_data(img)
                results['exif_data'] = exif_result['data']
                
                # Extract GPS from EXIF
                if 'gps' in exif_result:
                    results['gps_data'] = exif_result['gps']
                
                # Extract camera info
                results['camera_info'] = self.extract_camera_info(exif_result['data'])
                
                # Security analysis
                results['security_issues'] = self.security_analysis(results)
        
        except Exception as e:
            results['error'] = f"Failed to analyze image: {str(e)}"
        
        return results
    
    def get_file_details(self, path):
        """Get basic file information"""
        stat = path.stat()
        
        return {
            'filename': path.name,
            'filepath': str(path),
            'size_bytes': stat.st_size,
            'size_human': self.format_size(stat.st_size),
            'created': datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
            'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
            'md5_hash': self.calculate_hash(path, 'md5'),
            'sha256_hash': self.calculate_hash(path, 'sha256'),
            'permissions': oct(stat.st_mode)[-3:],
            'owner': stat.st_uid,
            'group': stat.st_gid
        }
    
    def get_image_properties(self, img):
        """Get image technical properties"""
        properties = {
            'format': img.format,
            'mode': img.mode,
            'size': f"{img.width} × {img.height} pixels",
            'width': img.width,
            'height': img.height,
            'aspect_ratio': self.calculate_aspect_ratio(img.width, img.height),
            'has_alpha': 'A' in img.mode,
            'is_animated': getattr(img, 'is_animated', False),
            'bits_per_pixel': self.get_bits_per_pixel(img),
            'color_profile': self.check_color_profile(img),
            'dpi': self.get_dpi(img)
        }
        
        # Add compression info if available
        if hasattr(img, 'info'):
            properties['compression'] = img.info.get('compression', 'Unknown')
            properties['progressive'] = img.info.get('progressive', False)
        
        return properties
    
    def extract_exif_data(self, img):
        """Extract ALL EXIF metadata"""
        exif_data = {}
        gps_data = {}
        
        try:
            if hasattr(img, '_getexif') and img._getexif():
                for tag_id, value in img._getexif().items():
                    tag_name = TAGS.get(tag_id, tag_id)
                    
                    # Handle GPS data
                    if tag_name == 'GPSInfo':
                        gps_info = self.decode_gps_info(value)
                        if gps_info:
                            gps_data = gps_info
                            exif_data['GPSInfo'] = gps_info
                    else:
                        # Format value for display
                        formatted_value = self.format_exif_value(tag_name, value)
                        exif_data[tag_name] = formatted_value
        except Exception as e:
            exif_data['error'] = str(e)
        
        return {'data': exif_data, 'gps': gps_data}
    
    def decode_gps_info(self, gps_info):
        """Decode GPS information from EXIF"""
        if not gps_info:
            return {}
        
        decoded = {}
        
        try:
            # GPS Latitude
            if 2 in gps_info and 1 in gps_info:
                lat_ref = gps_info.get(1, 'N')
                lat_data = gps_info[2]
                lat = self.convert_to_degrees(lat_data)
                if lat_ref != 'N':
                    lat = -lat
                decoded['latitude'] = lat
                decoded['latitude_ref'] = lat_ref
            
            # GPS Longitude
            if 4 in gps_info and 3 in gps_info:
                lon_ref = gps_info.get(3, 'E')
                lon_data = gps_info[4]
                lon = self.convert_to_degrees(lon_data)
                if lon_ref != 'E':
                    lon = -lon
                decoded['longitude'] = lon
                decoded['longitude_ref'] = lon_ref
            
            # GPS Altitude
            if 6 in gps_info:
                alt_ref = gps_info.get(5, 0)  # 0 = above sea level, 1 = below sea level
                alt = gps_info[6]
                if isinstance(alt, tuple):
                    alt = alt[0] / alt[1]
                decoded['altitude'] = alt
                decoded['altitude_ref'] = 'above sea level' if alt_ref == 0 else 'below sea level'
            
            # GPS Timestamp
            if 7 in gps_info:
                time_data = gps_info[7]
                if isinstance(time_data, tuple) and len(time_data) == 3:
                    hours, minutes, seconds = time_data
                    if isinstance(hours, tuple):
                        hours = hours[0] / hours[1]
                    if isinstance(minutes, tuple):
                        minutes = minutes[0] / minutes[1]
                    if isinstance(seconds, tuple):
                        seconds = seconds[0] / seconds[1]
                    decoded['gps_time'] = f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d}"
            
            # GPS Date
            if 29 in gps_info:
                date_str = gps_info[29]
                decoded['gps_date'] = date_str
            
            # Create Google Maps link if coordinates exist
            if 'latitude' in decoded and 'longitude' in decoded:
                lat = decoded['latitude']
                lon = decoded['longitude']
                decoded['google_maps_url'] = f"https://maps.google.com/?q={lat},{lon}"
                decoded['openstreetmap_url'] = f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}"
        
        except Exception as e:
            decoded['error'] = f"GPS decode error: {str(e)}"
        
        return decoded
    
    def extract_camera_info(self, exif_data):
        """Extract camera and lens information"""
        camera = {}
        
        # Make and model
        camera['make'] = exif_data.get('Make', 'Unknown')
        camera['model'] = exif_data.get('Model', 'Unknown')
        
        # Lens info
        camera['lens_make'] = exif_data.get('LensMake', 'Unknown')
        camera['lens_model'] = exif_data.get('LensModel', 'Unknown')
        camera['focal_length'] = exif_data.get('FocalLength', 'Unknown')
        camera['max_aperture'] = exif_data.get('MaxApertureValue', 'Unknown')
        
        # Exposure settings
        camera['exposure_time'] = exif_data.get('ExposureTime', 'Unknown')
        camera['f_number'] = exif_data.get('FNumber', 'Unknown')
        camera['iso'] = exif_data.get('ISOSpeedRatings', 'Unknown')
        camera['exposure_program'] = exif_data.get('ExposureProgram', 'Unknown')
        camera['exposure_bias'] = exif_data.get('ExposureBiasValue', 'Unknown')
        
        # Flash info
        camera['flash'] = exif_data.get('Flash', 'Unknown')
        camera['flash_mode'] = exif_data.get('FlashMode', 'Unknown')
        
        # Date and time
        camera['date_time'] = exif_data.get('DateTime', 'Unknown')
        camera['date_time_original'] = exif_data.get('DateTimeOriginal', 'Unknown')
        camera['date_time_digitized'] = exif_data.get('DateTimeDigitized', 'Unknown')
        
        # Software
        camera['software'] = exif_data.get('Software', 'Unknown')
        camera['artist'] = exif_data.get('Artist', 'Unknown')
        camera['copyright'] = exif_data.get('Copyright', 'Unknown')
        
        # Image settings
        camera['metering_mode'] = exif_data.get('MeteringMode', 'Unknown')
        camera['white_balance'] = exif_data.get('WhiteBalance', 'Unknown')
        camera['scene_capture_type'] = exif_data.get('SceneCaptureType', 'Unknown')
        
        return camera
    
    def security_analysis(self, results):
        """Analyze for security issues"""
        issues = []
        
        # Check for GPS data
        if results.get('gps_data'):
            if 'latitude' in results['gps_data']:
                issues.append({
                    'type': 'GPS_LOCATION',
                    'risk': 'HIGH',
                    'description': 'Image contains GPS coordinates',
                    'details': f"Location: {results['gps_data'].get('latitude')}, {results['gps_data'].get('longitude')}",
                    'recommendation': 'Remove GPS data before sharing publicly'
                })
        
        # Check for personal information
        camera_info = results.get('camera_info', {})
        
        if camera_info.get('artist'):
            issues.append({
                'type': 'PERSONAL_INFO',
                'risk': 'MEDIUM',
                'description': 'Artist/creator name found',
                'details': f"Name: {camera_info['artist']}",
                'recommendation': 'Remove personal information'
            })
        
        if camera_info.get('copyright'):
            issues.append({
                'type': 'COPYRIGHT_INFO',
                'risk': 'LOW',
                'description': 'Copyright information found',
                'details': f"Copyright: {camera_info['copyright']}",
                'recommendation': 'Review copyright information'
            })
        
        # Check for exact date/time
        if camera_info.get('date_time_original') != 'Unknown':
            issues.append({
                'type': 'TIMESTAMP',
                'risk': 'MEDIUM',
                'description': 'Exact creation timestamp found',
                'details': f"Date/Time: {camera_info['date_time_original']}",
                'recommendation': 'Strip timestamps for privacy'
            })
        
        # Check for serial numbers
        exif_data = results.get('exif_data', {})
        for key, value in exif_data.items():
            if 'serial' in key.lower():
                issues.append({
                    'type': 'DEVICE_SERIAL',
                    'risk': 'HIGH',
                    'description': 'Device serial number found',
                    'details': f"{key}: {value}",
                    'recommendation': 'Remove serial numbers before sharing'
                })
        
        return issues
    
    def generate_preview(self, filepath):
        """Generate thumbnail preview"""
        try:
            with Image.open(filepath) as img:
                # Create thumbnail
                img.thumbnail((300, 300))
                
                # Convert to base64
                buffered = BytesIO()
                img.save(buffered, format="PNG")
                img_str = base64.b64encode(buffered.getvalue()).decode()
                
                return f"data:image/png;base64,{img_str}"
        except:
            return None
    
    # Helper methods
    def format_size(self, bytes_num):
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_num < 1024.0:
                return f"{bytes_num:.1f} {unit}"
            bytes_num /= 1024.0
        return f"{bytes_num:.1f} TB"
    
    def calculate_hash(self, path, algorithm='md5'):
        """Calculate file hash"""
        hash_func = hashlib.md5() if algorithm == 'md5' else hashlib.sha256()
        
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)
        
        return hash_func.hexdigest()
    
    def calculate_aspect_ratio(self, width, height):
        """Calculate aspect ratio"""
        from math import gcd
        divisor = gcd(width, height)
        return f"{width//divisor}:{height//divisor}"
    
    def get_bits_per_pixel(self, img):
        """Get bits per pixel"""
        if img.mode == '1':
            return 1
        elif img.mode in ['L', 'P']:
            return 8
        elif img.mode in ['RGB', 'YCbCr', 'LAB']:
            return 24
        elif img.mode == 'RGBA':
            return 32
        elif img.mode == 'CMYK':
            return 32
        else:
            return 'Unknown'
    
    def check_color_profile(self, img):
        """Check for color profile"""
        if hasattr(img, 'info') and 'icc_profile' in img.info:
            return 'Has ICC profile'
        return 'No color profile'
    
    def get_dpi(self, img):
        """Get DPI information"""
        dpi = (72, 72)  # Default
        if hasattr(img, 'info'):
            if 'dpi' in img.info:
                dpi = img.info['dpi']
            elif 'jfif_density' in img.info:
                dpi = img.info['jfif_density']
        return f"{dpi[0]} × {dpi[1]} DPI"
    
    def convert_to_degrees(self, value):
        """Convert GPS coordinates to degrees"""
        if isinstance(value, tuple):
            d, m, s = value
            return d + (m / 60.0) + (s / 3600.0)
        return value
    
    def format_exif_value(self, tag_name, value):
        """Format EXIF value for display"""
        if isinstance(value, bytes):
            try:
                return value.decode('utf-8', errors='ignore').strip()
            except:
                return str(value)
        elif isinstance(value, tuple):
            # Handle rational numbers
            if len(value) == 2:
                try:
                    return f"{value[0]}/{value[1]} ≈ {value[0]/value[1]:.3f}"
                except:
                    pass
            return str(value)
        else:
            return str(value)

# Create analyzer instance
analyzer = DebianImageAnalyzer()

# Flask Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Check if it's an image
    if not file.filename.lower().endswith(('.jpg', '.jpeg', '.png', '.tiff', '.tif', '.webp', '.bmp', '.gif')):
        return jsonify({'error': 'Please upload an image file (JPG, PNG, TIFF, etc.)'}), 400
    
    try:
        # Save file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{file.filename}"
        filepath = UPLOAD_FOLDER / filename
        
        file.save(filepath)
        
        # Analyze image
        results = analyzer.analyze_image(filepath)
        
        return jsonify({
            'success': True,
            'filename': filename,
            'results': results
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/cleanup', methods=['POST'])
def cleanup_files():
    """Remove uploaded files"""
    try:
        for file in UPLOAD_FOLDER.glob('*'):
            if file.is_file():
                file.unlink()
        
        return jsonify({'success': True, 'message': 'All files deleted'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'system': 'Debian Image Metadata Analyzer',
        'author': 'CHETAN MALIK',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════╗
║           Debian Image Metadata Analyzer                 ║
║                 Author: CHETAN MALIK                     ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    
[✓] Server starting on http://localhost:5000
[✓] Upload directory: uploads/
[✓] Press Ctrl+C to stop
    
Supported formats: JPG, PNG, TIFF, WEBP, BMP, GIF
    """)
    
    app.run(host='0.0.0.0', port=5000, debug=True)