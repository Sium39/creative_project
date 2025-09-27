import bpy
import json

log_file = open('/home/sium/Desktop/creative_project/blender_log.txt', 'a')

try:
    with open('/home/sium/Desktop/creative_project/contours.json', 'r') as f:
        contour_data = json.load(f)
    log_file.write(f"Loaded contour data with {len(contour_data)} contours\n")

    scale_factor = 10  # Scale up coordinates to make curves bigger

    for contour_points in contour_data:
        curve_data = bpy.data.curves.new('contour_curve', type='CURVE')
        curve_data.dimensions = '3D'
        curve_data.extrude = 0.1  # Add thickness to curves

        polyline = curve_data.splines.new('POLY')
        polyline.points.add(len(contour_points) - 1)

        for i, point in enumerate(contour_points):
            x, y = point
            polyline.points[i].co = (x * scale_factor, y * scale_factor, 0, 1)

        curve_obj = bpy.data.objects.new('Contour', curve_data)
        bpy.context.collection.objects.link(curve_obj)

    bpy.ops.wm.save_as_mainfile(filepath='/home/sium/Desktop/creative_project/contours_imported.blend')

    log_file.write("Successfully created curves in Blender\n")
    log_file.write("Saved Blender scene as contours_imported.blend\n")
except Exception as e:
    log_file.write(f"Error: {e}\n")

log_file.close()
