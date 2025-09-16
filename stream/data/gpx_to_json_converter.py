import xml.etree.ElementTree as ET
import json
import glob

def parse_gpx(file_path):
    """
    Parses a GPX file and extracts timestamp and location data.

    Args:
    file_path (str): Path to the GPX file.

    Returns:
    list: A list of dictionaries containing timestamp and location data.
    """
    tree = ET.parse(file_path)
    root = tree.getroot()

    # Namespace to access the elements
    namespace = {'default': 'http://www.topografix.com/GPX/1/1'}

    # Extracting track points
    track_points = []
    for trkpt in root.findall('.//default:trkpt', namespace):
        lat = trkpt.get('lat')
        lon = trkpt.get('lon')
        time = trkpt.find('./default:time', namespace).text if trkpt.find('./default:time', namespace) is not None else None
        
        track_points.append({
            'timestamp': time,
            'latitude': lat,
            'longitude': lon
        })

    return track_points

def convert_gpx_to_json(input_folder, output_folder):
    """
    Converts all GPX files in a folder to JSON format and saves them in the output folder.

    Args:
    input_folder (str): Path to the folder containing GPX files.
    output_folder (str): Path to the folder where JSON files will be saved.
    """
    for gpx_file in glob.glob(input_folder + '/*.gpx'):
        data = parse_gpx(gpx_file)
        json_file = output_folder + '/' + gpx_file.split('/')[-1].replace('.gpx', '.json')
        with open(json_file, 'w') as f:
            json.dump(data, f, indent=4)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("Usage: python gpx_to_json_converter.py <input_folder> <output_folder>")
        sys.exit(1)

    input_folder = sys.argv[1]
    output_folder = sys.argv[2]

    convert_gpx_to_json(input_folder, output_folder)
    print("Conversion completed.")
