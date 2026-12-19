"""Read-only Blender background inventory. Does not save or change scene data."""
import json
import bpy

meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
empty = [obj.name for obj in meshes if not obj.data.polygons]
print("STUDIO_INVENTORY", json.dumps({
    "version": bpy.app.version_string,
    "scene": bpy.context.scene.name,
    "meshes": len(meshes),
    "source_polygons": sum(len(obj.data.polygons) for obj in meshes),
    "negative_scale": sum(min(obj.scale) < 0 for obj in meshes),
    "without_uv": sum(not obj.data.uv_layers for obj in meshes),
    "empty": len(empty),
    "first_empty": empty[:3],
}))
if not meshes or empty:
    raise RuntimeError("Expected at least one mesh and no empty meshes")
