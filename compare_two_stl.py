import open3d as o3d
import numpy as np
import os

# -----------------------------
# STL paths
# -----------------------------

stl1 = r"stl\original\ESB-02.STL"
stl2 = r"stl\rotation\ESB-02_rotate_shifted.stl"

# -----------------------------
# parameters
# -----------------------------

num_points = 50000

# -----------------------------
# check files
# -----------------------------

if not os.path.exists(stl1):
    print("gear.stl not found")
    exit()

if not os.path.exists(stl2):
    print("gear_shifted_rotated.stl not found")
    exit()

# -----------------------------
# load meshes
# -----------------------------

mesh1 = o3d.io.read_triangle_mesh(stl1)
mesh2 = o3d.io.read_triangle_mesh(stl2)

mesh1.compute_vertex_normals()
mesh2.compute_vertex_normals()

print("STL files loaded")

# -----------------------------
# convert to point cloud
# -----------------------------

pcd1 = mesh1.sample_points_uniformly(number_of_points=num_points)
pcd2 = mesh2.sample_points_uniformly(number_of_points=num_points)

print("Point clouds generated")

# -----------------------------
# color
# -----------------------------

pcd1.paint_uniform_color([1, 0, 0])  # red
pcd2.paint_uniform_color([0, 1, 0])  # green

# -----------------------------
# visualize
# -----------------------------

o3d.visualization.draw_geometries(
    [pcd1, pcd2],
    window_name="STL Compare",
    width=1024,
    height=768
)