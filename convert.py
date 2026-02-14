import json
import os

input_file = "response.json"
points_out = "output/points.geojson"
lines_out  = "output/lines.geojson"

os.makedirs('output', exist_ok = True)

with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)




points = []
lines  = []



if 'alerts' in data:

    alert_count = 0
    
    for alert in data['alerts']:

        alert_count += 1


        if 'location' in alert and 'x' in alert['location'] and 'y' in alert['location']:

            point_feature = {

                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [alert['location']['x'], alert['location']['y']]
                    },
                    "properties": {
                        "type": alert['type'],
                        "street": alert.get('street', None),
                        "reliability": alert['reliability'],
                        "report_description": alert.get('reportDescription', None)
                    }
            }

            points.append(point_feature)



    print(f"read {alert_count} alerts (points)")



if 'irregularities' in data:


    ireg_count = 0

    for irregularity in data['irregularities']:

        ireg_count += 1

    


        if 'line' in irregularity and irregularity['line']:

            coordinates = [[point['x'], point['y']] for point in irregularity['line']]

            line_feature = {
            
                    "type": "Feature",
                    "geometry": {
                        "type": "LineString",
                        "coordinates": coordinates
                    },
                    "properties": irregularity
            }

            lines.append(line_feature)


    print(f"read {ireg_count} irregularities (lines)")



if 'jams' in data:


    jam_count = 0

    for jam in data['jams']:

        jam_count += 1

    


        if 'line' in jam and jam['line']:

            coordinates = [[point['x'], point['y']] for point in jam['line']]

            line_feature = {
            
                    "type": "Feature",
                    "geometry": {
                        "type": "LineString",
                        "coordinates": coordinates
                    },
                    "properties": jam
                    }

            lines.append(line_feature)


    print(f"lido {jam_count} jams (lines)")




if points:


    geojson_points = {
        "type" : "FeatureCollection",
        "features": points
    }

    with open(points_out, 'w', encoding='utf-8') as f:
        json.dump(geojson_points, f, ensure_ascii = False, indent = 4)

    print(f"written {points_out}")



if lines:

    geojson_lines = {
        "type": "FeatureCollection",
        "features": lines
    }

    with open(lines_out, 'w', encoding='utf-8') as f:
            json.dump(geojson_lines, f, ensure_ascii = False, indent = 4)

    print(f"written {lines_out}")

