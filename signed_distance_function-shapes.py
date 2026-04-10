import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# ============================================================
# SIGNED DISTANCE FUNCTION (SDF) - SIMPLE TUTORIAL
# ============================================================

# What is an SDF?
# An SDF returns the shortest distance from a point to a surface.
# - Negative value = point is INSIDE the shape
# - Positive value = point is OUTSIDE the shape
# - Zero value = point is ON the surface


# ============================================================
# 1. SDF FOR A CIRCLE (2D)
# ============================================================

def sdf_circle(point, center, radius):
    """
    Calculate signed distance from a point to a circle.
    
    Args:
        point: (x, y) - the point we're measuring from
        center: (cx, cy) - center of the circle
        radius: r - radius of the circle
    
    Returns:
        Distance value (negative=inside, positive=outside)
    """
    px, py = point
    cx, cy = center
    
    # Calculate distance from point to center
    distance_to_center = np.sqrt((px - cx)**2 + (py - cy)**2)
    
    # Subtract radius to get signed distance
    signed_distance = distance_to_center - radius
    
    return signed_distance


# ============================================================
# 2. SDF FOR A RECTANGLE (2D)
# ============================================================

def sdf_rectangle(point, center, width, height):
    """
    Calculate signed distance from a point to a rectangle.
    
    Args:
        point: (x, y) - the point we're measuring from
        center: (cx, cy) - center of the rectangle
        width: w - width of the rectangle
        height: h - height of the rectangle
    
    Returns:
        Distance value (negative=inside, positive=outside)
    """
    px, py = point
    cx, cy = center
    
    # Calculate how far the point is from the rectangle edges
    dx = abs(px - cx) - width / 2
    dy = abs(py - cy) - height / 2
    
    # Distance to the nearest edge
    # If point is outside: use Euclidean distance
    # If point is inside: use negative of max distance
    outside_distance = np.sqrt(max(dx, 0)**2 + max(dy, 0)**2)
    inside_distance = min(max(dx, dy), 0)
    
    return outside_distance + inside_distance


# ============================================================
# 3. TEST: QUERY SPECIFIC POINTS
# ============================================================

def test_sdf():
    """Test the SDF by checking different points"""
    print("=" * 60)
    print("TESTING SDF - CIRCLE (radius = 2)")
    print("=" * 60)
    
    # Define a circle at origin with radius 2
    center = (0, 0)
    radius = 2
    
    # Test some points
    test_points = [
        (0, 0),      # Center - should be inside
        (1, 0),      # Inside
        (2, 0),      # On surface
        (3, 0),      # Outside
        (1.5, 1.5),  # Inside (diagonal)
        (3, 3),      # Far outside
    ]
    
    for point in test_points:
        distance = sdf_circle(point, center, radius)
        
        # Determine if inside, on surface, or outside
        if distance < -0.01:
            status = "INSIDE"
        elif distance > 0.01:
            status = "OUTSIDE"
        else:
            status = "ON SURFACE"
        
        print(f"Point {str(point):12} | Distance: {distance:7.3f} | {status}")
    
    print()


# ============================================================
# 4. VISUALIZATION 1: 2D HEATMAP OF CIRCLE SDF
# ============================================================

def visualize_circle_2d():
    """Create a 2D heatmap showing the SDF of a circle"""
    print("Creating visualization 1: 2D Circle SDF Heatmap...")
    
    # Create a grid of points
    resolution = 150
    x = np.linspace(-5, 5, resolution)
    y = np.linspace(-5, 5, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate SDF value for each point in the grid
    sdf_values = np.zeros_like(X)
    for i in range(resolution):
        for j in range(resolution):
            point = (X[i, j], Y[i, j])
            sdf_values[i, j] = sdf_circle(point, center=(0, 0), radius=2)
    
    # Create figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # LEFT: Heatmap
    im = ax1.contourf(X, Y, sdf_values, levels=30, cmap='RdBu_r')
    # Draw the actual surface (where SDF = 0) in black
    ax1.contour(X, Y, sdf_values, levels=[0], colors='black', linewidths=3)
    ax1.set_title('2D SDF Heatmap - Circle\n(Red=Inside, Blue=Outside)', fontsize=12, fontweight='bold')
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_aspect('equal')
    cbar1 = plt.colorbar(im, ax=ax1)
    cbar1.set_label('Distance')
    
    # RIGHT: 3D Surface plot
    ax2 = fig.add_subplot(122, projection='3d')
    ax2.plot_surface(X, Y, sdf_values, cmap='viridis', alpha=0.8)
    ax2.set_title('3D View of SDF Values\n(Height = Distance from Surface)', fontsize=12, fontweight='bold')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_zlabel('SDF Value')
    
    plt.tight_layout()
    plt.savefig('sdf_circle_2d.png', dpi=150)
    plt.show()
    print("✓ Saved: sdf_circle_2d.png\n")


# ============================================================
# 5. VISUALIZATION 2: 2D HEATMAP OF RECTANGLE SDF
# ============================================================

def visualize_rectangle_2d():
    """Create a 2D heatmap showing the SDF of a rectangle"""
    print("Creating visualization 2: 2D Rectangle SDF Heatmap...")
    
    # Create a grid of points
    resolution = 150
    x = np.linspace(-5, 5, resolution)
    y = np.linspace(-5, 5, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate SDF value for each point
    sdf_values = np.zeros_like(X)
    for i in range(resolution):
        for j in range(resolution):
            point = (X[i, j], Y[i, j])
            sdf_values[i, j] = sdf_rectangle(point, center=(0, 0), width=3, height=2)
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # LEFT: Heatmap
    im = ax1.contourf(X, Y, sdf_values, levels=30, cmap='coolwarm')
    ax1.contour(X, Y, sdf_values, levels=[0], colors='black', linewidths=3)
    ax1.set_title('2D SDF Heatmap - Rectangle\n(Red=Inside, Blue=Outside)', fontsize=12, fontweight='bold')
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_aspect('equal')
    cbar1 = plt.colorbar(im, ax=ax1)
    cbar1.set_label('Distance')
    
    # RIGHT: 3D Surface plot
    ax2 = fig.add_subplot(122, projection='3d')
    ax2.plot_surface(X, Y, sdf_values, cmap='plasma', alpha=0.8)
    ax2.set_title('3D View of Rectangle SDF', fontsize=12, fontweight='bold')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_zlabel('SDF Value')
    
    plt.tight_layout()
    plt.savefig('sdf_rectangle_2d.png', dpi=150)
    plt.show()
    print("✓ Saved: sdf_rectangle_2d.png\n")


# ============================================================
# 6. VISUALIZATION 3: SIDE-BY-SIDE COMPARISON
# ============================================================

def visualize_comparison():
    """Compare SDF for circle and rectangle side by side"""
    print("Creating visualization 3: Circle vs Rectangle Comparison...")
    
    # Create grid
    resolution = 150
    x = np.linspace(-5, 5, resolution)
    y = np.linspace(-5, 5, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate SDF for circle
    sdf_circle_values = np.zeros_like(X)
    for i in range(resolution):
        for j in range(resolution):
            sdf_circle_values[i, j] = sdf_circle((X[i, j], Y[i, j]), (0, 0), 2)
    
    # Calculate SDF for rectangle
    sdf_rect_values = np.zeros_like(X)
    for i in range(resolution):
        for j in range(resolution):
            sdf_rect_values[i, j] = sdf_rectangle((X[i, j], Y[i, j]), (0, 0), 3, 2)
    
    # Create figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # LEFT: Circle
    im1 = ax1.contourf(X, Y, sdf_circle_values, levels=30, cmap='RdBu_r')
    ax1.contour(X, Y, sdf_circle_values, levels=[0], colors='black', linewidths=3)
    ax1.set_title('Circle SDF', fontsize=13, fontweight='bold')
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_aspect('equal')
    plt.colorbar(im1, ax=ax1, label='Distance')
    
    # RIGHT: Rectangle
    im2 = ax2.contourf(X, Y, sdf_rect_values, levels=30, cmap='RdBu_r')
    ax2.contour(X, Y, sdf_rect_values, levels=[0], colors='black', linewidths=3)
    ax2.set_title('Rectangle SDF', fontsize=13, fontweight='bold')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_aspect('equal')
    plt.colorbar(im2, ax=ax2, label='Distance')
    
    plt.tight_layout()
    plt.savefig('sdf_comparison.png', dpi=150)
    plt.show()
    print("✓ Saved: sdf_comparison.png\n")


# ============================================================
# 7. VISUALIZATION 4: 3D SPHERE SLICES
# ============================================================

def sdf_sphere_3d(point, center, radius):
    """Calculate SDF for a 3D sphere"""
    distance_to_center = np.linalg.norm(np.array(point) - np.array(center))
    return distance_to_center - radius


def visualize_sphere_slices():
    """Show 3D sphere SDF as 2D cross-sectional slices"""
    print("Creating visualization 4: 3D Sphere Slices...")
    
    # Create grid
    resolution = 100
    coord = np.linspace(-5, 5, resolution)
    C1, C2 = np.meshgrid(coord, coord)
    
    # Create 3 slices through the sphere
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Slice 1: XY plane (Z = 0)
    sdf_xy = np.zeros_like(C1)
    for i in range(resolution):
        for j in range(resolution):
            point = (C1[i, j], C2[i, j], 0)
            sdf_xy[i, j] = sdf_sphere_3d(point, (0, 0, 0), 2)
    
    im1 = axes[0].contourf(C1, C2, sdf_xy, levels=25, cmap='RdBu_r')
    axes[0].contour(C1, C2, sdf_xy, levels=[0], colors='black', linewidths=2)
    axes[0].set_title('XY Plane (Z=0)', fontsize=12, fontweight='bold')
    axes[0].set_aspect('equal')
    plt.colorbar(im1, ax=axes[0])
    
    # Slice 2: XZ plane (Y = 0)
    sdf_xz = np.zeros_like(C1)
    for i in range(resolution):
        for j in range(resolution):
            point = (C1[i, j], 0, C2[i, j])
            sdf_xz[i, j] = sdf_sphere_3d(point, (0, 0, 0), 2)
    
    im2 = axes[1].contourf(C1, C2, sdf_xz, levels=25, cmap='RdBu_r')
    axes[1].contour(C1, C2, sdf_xz, levels=[0], colors='black', linewidths=2)
    axes[1].set_title('XZ Plane (Y=0)', fontsize=12, fontweight='bold')
    axes[1].set_aspect('equal')
    plt.colorbar(im2, ax=axes[1])
    
    # Slice 3: YZ plane (X = 0)
    sdf_yz = np.zeros_like(C1)
    for i in range(resolution):
        for j in range(resolution):
            point = (0, C1[i, j], C2[i, j])
            sdf_yz[i, j] = sdf_sphere_3d(point, (0, 0, 0), 2)
    
    im3 = axes[2].contourf(C1, C2, sdf_yz, levels=25, cmap='RdBu_r')
    axes[2].contour(C1, C2, sdf_yz, levels=[0], colors='black', linewidths=2)
    axes[2].set_title('YZ Plane (X=0)', fontsize=12, fontweight='bold')
    axes[2].set_aspect('equal')
    plt.colorbar(im3, ax=axes[2])
    
    fig.suptitle('3D Sphere SDF - Cross-Sectional Slices', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('sdf_sphere_slices.png', dpi=150)
    plt.show()
    print("✓ Saved: sdf_sphere_slices.png\n")


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":
    print("\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║   SIGNED DISTANCE FUNCTION (SDF) - SIMPLE TUTORIAL   ║")
    print("╚════════════════════════════════════════════════════════╝")
    print("\n")
    
    # Step 1: Test the SDF with specific points
    test_sdf()
    
    # Step 2: Create visualizations
    visualize_circle_2d()
    visualize_rectangle_2d()
    visualize_comparison()
    visualize_sphere_slices()
    
    print("╔════════════════════════════════════════════════════════╗")
    print("║            All visualizations completed!              ║")
    print("║   Check the PNG files in your current directory       ║")
    print("╚════════════════════════════════════════════════════════╝")
    print("\n")