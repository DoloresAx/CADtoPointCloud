import open3d as o3d
import numpy as np

# Step 1: Load STL mesh from CAD export
mesh_path = r"stl\NEMA 23 Stepper Motor Mounting Bracket - High Strength Design (1).STL" 


mesh = o3d.io.read_triangle_mesh(mesh_path)

# Optional: Clean mesh (remove degenerate triangles, fix normals)
mesh.remove_degenerate_triangles()
mesh.remove_duplicated_triangles()
mesh.remove_duplicated_vertices()
mesh.remove_non_manifold_edges()
mesh.compute_vertex_normals()

print(f"Mesh loaded: {len(mesh.vertices)} vertices, {len(mesh.triangles)} triangles")

# Step 2: Sample uniform points from mesh surface → Point Cloud
number_of_points = 50000  # Increase for denser cloud (e.g., 50000); balance density vs. compute time
pcd = mesh.sample_points_uniformly(number_of_points=number_of_points)

print(f"Point cloud generated: {len(pcd.points)} points")

# Step 3: Visualize
o3d.visualization.draw_geometries([pcd],
                                  window_name="CAD Point Cloud",
                                  width=1024, height=768)

# Step 4: Save point cloud (PLY for CloudCompare/ROS)
output_path = "cad_pointcloud.ply"
o3d.io.write_point_cloud(output_path, pcd)
print(f"Saved point cloud to: {output_path}")
