import folium

# Step 1: Create a base map centered at a latitude and longitude with a zoom level
m = folium.Map(location=[20, 0], zoom_start=2)

# Step 2: Add markers for notable cities with popups
folium.Marker(location=[40.7128, -74.0060], popup="New York City").add_to(m)
folium.Marker(location=[51.5074, -0.1278], popup="London").add_to(m)
folium.Marker(location=[35.6895, 139.6917], popup="Tokyo").add_to(m)

# Step 3: Add a circle marker
folium.CircleMarker(
    location=[34.0522, -118.2437],
    radius=50,
    popup="Los Angeles",
    color="blue",
    fill=True,
    fill_color="blue"
).add_to(m)

# Step 4: Add a different tile layer
folium.TileLayer(
    'Stamen Terrain',
    attr='Map tiles by Stamen Design, under CC BY 3.0. Data by OpenStreetMap, under ODbL.'
).add_to(m)


# Step 5: Enable layer control
folium.LayerControl().add_to(m)

# Step 6: Save the map to an HTML file
m.save("interactive_map_full.html")

print("Map has been created and saved as 'interactive_map_full.html'. Open this file in your web browser to view the interactive map.")