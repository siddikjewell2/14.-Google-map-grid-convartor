# desktop_app.py ফাইল তৈরি করুন
@'
import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
import os
import tempfile
import sys

class BangladeshGridMap:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("বাংলাদেশ গ্রিড ম্যাপ সিস্টেম")
        self.window.geometry("900x700")
        self.window.configure(bg="#f0f0f0")
        
        # হেডার
        header = tk.Frame(self.window, bg="#006a4e", height=80)
        header.pack(fill=tk.X)
        
        title = tk.Label(header, text="🇧🇩 বাংলাদেশ গ্রিড রেফারেন্স ম্যাপ", 
                        font=("Arial", 20, "bold"), fg="white", bg="#006a4e")
        title.pack(pady=20)
        
        # মূল কন্টেন্ট
        main_frame = tk.Frame(self.window, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # বাম প্যানেল - কন্ট্রোলস
        left_panel = tk.Frame(main_frame, bg="white", relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        tk.Label(left_panel, text="কন্ট্রোল প্যানেল", font=("Arial", 14, "bold"), 
                bg="white", fg="#006a4e").pack(pady=15)
        
        # গ্রিড লেভেল সিলেকশন
        tk.Label(left_panel, text="গ্রিড লেভেল নির্বাচন:", bg="white").pack(anchor=tk.W, padx=15, pady=5)
        self.grid_var = tk.StringVar(value="1 ডিগ্রি")
        grid_combo = ttk.Combobox(left_panel, textvariable=self.grid_var, 
                                 values=["1 ডিগ্রি", "1 মিনিট", "1 সেকেন্ড"], state="readonly")
        grid_combo.pack(fill=tk.X, padx=15, pady=5)
        
        # বাটন ফ্রেম
        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="ম্যাপ খুলুন", command=self.open_map, 
                 bg="#006a4e", fg="white", font=("Arial", 11), padx=20, pady=8).pack(pady=5)
        
        tk.Button(button_frame, text="এক্সপোর্ট ডেটা", command=self.export_data,
                 bg="#e35d6a", fg="white", font=("Arial", 11), padx=20, pady=8).pack(pady=5)
        
        tk.Button(button_frame, text="প্রস্থান", command=self.window.quit,
                 bg="#666666", fg="white", font=("Arial", 11), padx=20, pady=8).pack(pady=5)
        
        # ইনফরমেশন
        info_frame = tk.Frame(left_panel, bg="#e8f4f8", relief=tk.SUNKEN, borderwidth=1)
        info_frame.pack(fill=tk.X, padx=15, pady=20)
        
        tk.Label(info_frame, text="ইনস্ট্রাকশন:", font=("Arial", 12, "bold"), 
                bg="#e8f4f8").pack(pady=5)
        
        instructions = [
            "1. 'ম্যাপ খুলুন' বাটনে ক্লিক করুন",
            "2. ব্রাউজারে ম্যাপ ওপেন হবে",
            "3. স্ক্রল করে জুম করুন",
            "4. গ্রিড লাইন দেখতে হবে",
            "5. ডেটা এক্সপোর্ট করতে পারেন"
        ]
        
        for inst in instructions:
            tk.Label(info_frame, text=inst, bg="#e8f4f8", justify=tk.LEFT).pack(anchor=tk.W, padx=10)
        
        # ডান প্যানেল - প্রিভিউ
        right_panel = tk.Frame(main_frame, bg="white", relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_panel, text="ম্যাপ প্রিভিউ", font=("Arial", 14, "bold"), 
                bg="white", fg="#006a4e").pack(pady=15)
        
        # ম্যাপ প্রিভিউ (সিম্পল টেক্সচার)
        preview_canvas = tk.Canvas(right_panel, bg="#e0e0e0", width=600, height=400)
        preview_canvas.pack(pady=20)
        
        # বাংলাদেশ আউটলাইন ড্র
        points = [300, 200, 400, 150, 500, 180, 450, 300, 350, 350, 300, 250]
        preview_canvas.create_polygon(points, fill="#4CAF50", outline="green", width=2)
        
        # গ্রিড লাইন ড্র
        for i in range(300, 600, 30):
            preview_canvas.create_line(i, 150, i, 350, fill="blue", width=1, dash=(2, 2))
        for i in range(150, 350, 30):
            preview_canvas.create_line(300, i, 500, i, fill="red", width=1, dash=(2, 2))
        
        # বটম ইনফো
        bottom_info = tk.Frame(self.window, bg="#2c3e50", height=40)
        bottom_info.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Label(bottom_info, text="বাংলাদেশ সেনাবাহিনী/পর্যটন কর্পোরেশন গ্রিড সিস্টেম", 
                fg="white", bg="#2c3e50").pack(pady=10)
    
    def open_map(self):
        """HTML ম্যাপ তৈরি এবং ব্রাউজারে খোলা"""
        grid_level = self.grid_var.get()
        level_value = "1" if "ডিগ্রি" in grid_level else ("0.0167" if "মিনিট" in grid_level else "0.0002778")
        
        html_content = f'''<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>বাংলাদেশ গ্রিড ম্যাপ - {grid_level}</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.7.1/dist/leaflet.css" />
    <style>
        body {{ margin: 0; padding: 0; font-family: 'Arial', sans-serif; }}
        #map {{ width: 100vw; height: 100vh; }}
        .controls {{
            position: absolute; top: 10px; right: 10px; 
            background: white; padding: 15px; border-radius: 8px;
            box-shadow: 0 0 15px rgba(0,0,0,0.2); z-index: 1000;
            max-width: 300px;
        }}
        .grid-info {{ position: absolute; bottom: 20px; left: 20px; 
                     background: white; padding: 10px; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="controls">
        <h3 style="color: #006a4e; margin-top: 0;">🇧🇩 বাংলাদেশ গ্রিড ম্যাপ</h3>
        <p><strong>গ্রিড লেভেল:</strong> {grid_level}</p>
        <p><strong>ইনস্ট্রাকশন:</strong></p>
        <ul>
            <li>স্ক্রল করে জুম করুন</li>
            <li>ড্রাগ করে ঘোরান</li>
            <li>গ্রিড লাইন: লাল/নীল</li>
            <li>বাংলাদেশ: সবুজ আয়তন</li>
        </ul>
        <button onclick="toggleGrid()" style="padding: 8px 15px; background: #006a4e; 
                color: white; border: none; border-radius: 4px; cursor: pointer;">
            গ্রিড টগল করুন
        </button>
    </div>
    
    <div id="map"></div>
    
    <script src="https://unpkg.com/leaflet@1.7.1/dist/leaflet.js"></script>
    <script>
        // বাংলাদেশের ম্যাপ
        var map = L.map('map').setView([23.6850, 90.3563], 7);
        
        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            attribution: '© OpenStreetMap contributors'
        }}).addTo(map);
        
        // বাংলাদেশ বাউন্ডারি
        var bangladeshBounds = [[20.38, 88.008], [26.638, 92.68]];
        L.rectangle(bangladeshBounds, {{
            color: "#006a4e",
            weight: 3,
            fillColor: "#4CAF50",
            fillOpacity: 0.2
        }}).addTo(map);
        
        // প্রধান শহরগুলো
        var cities = [
            {{name: "ঢাকা", lat: 23.8103, lon: 90.4125}},
            {{name: "চট্টগ্রাম", lat: 22.3569, lon: 91.7832}},
            {{name: "খুলনা", lat: 22.8456, lon: 89.5403}},
            {{name: "রাজশাহী", lat: 24.3745, lon: 88.6042}},
            {{name: "সিলেট", lat: 24.8949, lon: 91.8687}}
        ];
        
        cities.forEach(function(city) {{
            L.marker([city.lat, city.lon])
             .bindPopup("<b>" + city.name + "</b>")
             .addTo(map);
        }});
        
        // গ্রিড লাইন
        var gridLines = [];
        var gridSize = {level_value}; // গ্রিড সাইজ
        
        function addGridLines() {{
            // ল্যাটিটিউড লাইন (লাল)
            for(var lat = 20; lat <= 27; lat += gridSize) {{
                var line = L.polyline([[lat, 88], [lat, 93]], {{
                    color: 'red',
                    weight: 1,
                    opacity: 0.6,
                    dashArray: '5, 5'
                }});
                line.addTo(map);
                gridLines.push(line);
                
                // লেবেল
                L.marker([lat, 88.5], {{
                    icon: L.divIcon({{
                        html: '<div style="background: white; padding: 2px 5px; border-radius: 3px; font-size: 11px;">' + lat.toFixed(3) + '°</div>',
                        className: 'grid-label'
                    }})
                }}).addTo(map);
            }}
            
            // লংগিটিউড লাইন (নীল)
            for(var lon = 88; lon <= 93; lon += gridSize) {{
                var line = L.polyline([[20, lon], [27, lon]], {{
                    color: 'blue',
                    weight: 1,
                    opacity: 0.6,
                    dashArray: '5, 5'
                }});
                line.addTo(map);
                gridLines.push(line);
                
                // লেবেল
                L.marker([20.5, lon], {{
                    icon: L.divIcon({{
                        html: '<div style="background: white; padding: 2px 5px; border-radius: 3px; font-size: 11px;">' + lon.toFixed(3) + '°</div>',
                        className: 'grid-label'
                    }})
                }}).addTo(map);
            }}
        }}
        
        function toggleGrid() {{
            if (gridLines.length > 0) {{
                gridLines.forEach(function(line) {{
                    map.removeLayer(line);
                }});
                gridLines = [];
            }} else {{
                addGridLines();
            }}
        }}
        
        // শুরুতে গ্রিড যোগ করুন
        addGridLines();
        
        // বাউন্ডারি সেট
        map.setMaxBounds([[18, 86], [28, 94]]);
        
        console.log("বাংলাদেশ গ্রিড ম্যাপ লোড হয়েছে - {grid_level}");
    </script>
</body>
</html>'''
        
        # টেম্পরারি HTML ফাইল তৈরি
        temp_dir = tempfile.gettempdir()
        html_file = os.path.join(temp_dir, "bangladesh_grid_map.html")
        
        try:
            with open(html_file, "w", encoding="utf-8") as f:
                f.write(html_content)
            
            # ব্রাউজারে খুলুন
            webbrowser.open(f"file:///{html_file}")
            messagebox.showinfo("সফল", f"ম্যাপ খোলা হয়েছে!\nফাইল: {html_file}")
            
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"ম্যাপ খুলতে সমস্যা:\n{str(e)}")
    
    def export_data(self):
        """ডেটা এক্সপোর্ট"""
        messagebox.showinfo("এক্সপোর্ট", "এই ফিচারটি শীঘ্রই আসবে!\nডেটা এক্সপোর্ট অপশন।")
    
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = BangladeshGridMap()
    app.run()
'@ | Out-File -FilePath desktop_app.py -Encoding UTF8