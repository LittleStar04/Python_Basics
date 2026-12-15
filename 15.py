# Delete a key with del and uses .get()with a default fallback message
space_radar = {"galaxy": "Antromeda", "ships_detected": 8, "danger_level": "high"}
space_radar["ships_detected"] = 15 
del space_radar["danger_level"]
print("galaxy" in space_radar)
print("safety" in space_radar)
print(space_radar.get("captain", "No captain assigned"))