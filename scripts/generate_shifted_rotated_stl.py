import open3d as o3d
import numpy as np
import copy
import os

# -----------------------------
# Input / Output
# -----------------------------

input_stl = r"stl\original\ESB-02.STL"
output_stl = r"stl\rotation\ESB-02_rotate_shifted.stl"

# -----------------------------
# Shift (meters)
# -----------------------------

shift_x = 0.01   # 10mm
shift_y = 0.0
shift_z = 0.0

# -----------------------------
# Rotation (degrees)
# -----------------------------

rot_x = 0
rot_y = 2
rot_z = 5

# -----------------------------
# File check
# -----------------------------

if not os.path.exists(input_stl):
    print("STL file not found")
    exit()

# -----------------------------
# Load STL
# -----------------------------

mesh = o3d.io.read_triangle_mesh(input_stl)

if mesh.is_empty():
    print("Failed to load STL")
    exit()

mesh.compute_vertex_normals()

print("STL loaded")
print("Vertices:", len(mesh.vertices))
print("Triangles:", len(mesh.triangles))

# -----------------------------
# Copy mesh
# -----------------------------

transformed_mesh = copy.deepcopy(mesh)

# -----------------------------
# Rotation
# -----------------------------

rx = np.deg2rad(rot_x)
ry = np.deg2rad(rot_y)
rz = np.deg2rad(rot_z)

R = transformed_mesh.get_rotation_matrix_from_xyz((rx, ry, rz))

transformed_mesh.rotate(R, center=(0, 0, 0))

print("Rotation applied:", rot_x, rot_y, rot_z)

# -----------------------------
# Shift
# -----------------------------

transformed_mesh.translate((shift_x, shift_y, shift_z))

print("Shift applied:", shift_x, shift_y, shift_z)

# -----------------------------
# Save STL
# -----------------------------

o3d.io.write_triangle_mesh(output_stl, transformed_mesh)

print("Saved STL:", output_stl)

# -----------------------------
# Visualization
# -----------------------------

mesh.paint_uniform_color([1, 0, 0])      # red
transformed_mesh.paint_uniform_color([0, 1, 0])  # green

o3d.visualization.draw_geometries(
    [mesh, transformed_mesh],
    window_name="Shift + Rotation STL",
    width=1024,
    height=768
)