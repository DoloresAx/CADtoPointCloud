import open3d as o3d

# load STL
mesh = o3d.io.read_triangle_mesh(r"C:\Users\Administrator\Desktop\GitProject\CADtoPointCloud\stl\gear.stl" )

# compute normals
mesh.compute_vertex_normals()

# sample point cloud
pcd = mesh.sample_points_poisson_disk(50000)

# save
o3d.io.write_point_cloud("cad_pointcloud.ply", pcd)

# visualize
o3d.visualization.draw_geometries([pcd])