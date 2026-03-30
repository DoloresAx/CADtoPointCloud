import open3d as o3d
import copy
import os

# -----------------------------
# Input / Output STL
# -----------------------------

input_stl = r"stl\original\ESB-02.STL"
output_stl = r"stl\shifted\ESB-02_shifted.stl"

# shift values (meters)
shift_x = 0.01   # 10 mm

shift_y = 0.0
shift_z = 0.0

# -----------------------------
# Check file exists
# -----------------------------

if not os.path.exists(input_stl):
    print("Input STL not found!")
    exit()

# -----------------------------
# Load STL
# -----------------------------

mesh = o3d.io.read_triangle_mesh(input_stl)

if mesh.is_empty():
    print("Failed to load STL")
    exit()

print("STL loaded successfully")
print("Vertices:", len(mesh.vertices))
print("Triangles:", len(mesh.triangles))

# -----------------------------
# Copy mesh (safe)
# -----------------------------

shifted_mesh = copy.deepcopy(mesh)

# -----------------------------
# Apply shift
# -----------------------------

shifted_mesh.translate((shift_x, shift_y, shift_z))

print("Shift applied:", shift_x, shift_y, shift_z)

# -----------------------------
# Save shifted STL
# -----------------------------

o3d.io.write_triangle_mesh(output_stl, shifted_mesh)

print("Shifted STL saved at:")
print(output_stl)

# -----------------------------
# Optional visualization
# -----------------------------

mesh.paint_uniform_color([1, 0, 0])        # red
shifted_mesh.paint_uniform_color([0, 1, 0]) # green

o3d.visualization.draw_geometries(
    [mesh, shifted_mesh],
    window_name="Original vs Shifted STL",
    width=1024,
    height=768
)