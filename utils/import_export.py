import os
import tempfile
import zipfile

import bpy

def extract_archive(filepath: str) -> tuple[list[str], str]:
    """extract a compressed archive into a temporary directory and returns the filepaths of the extracted files and the temp directory"""
    temp_dir = tempfile.mkdtemp()
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".zip":
        with zipfile.ZipFile(filepath, "r") as zip_ref:
            zip_ref.extractall(temp_dir)
    elif ext == ".meddle":
        with zipfile.ZipFile(filepath, "r") as zip_ref:
            zip_ref.extractall(temp_dir)
    else:
        raise ValueError(f"[AetherBlend] Unsupported archive extension: {ext}")

    extracted_files = [os.path.join(temp_dir, f) for f in os.listdir(temp_dir)]
    return extracted_files, temp_dir

def search_for_model_files(directory: str) -> list[str]:
    """Search for 3D model files in a directory and return their filepaths."""
    model_extensions = [".gltf", ".glb", ".fbx"]
    found_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if os.path.splitext(file)[1].lower() in model_extensions:
                found_files.append(os.path.join(root, file))
    return found_files

def delete_temp_dir(temp_dir: str) -> None:
    """Delete a temporary directory and its contents."""
    if os.path.exists(temp_dir):
        for root, dirs, files in os.walk(temp_dir, topdown=False):
            for file in files:
                os.remove(os.path.join(root, file))
            for dir in dirs:
                os.rmdir(os.path.join(root, dir))
        os.rmdir(temp_dir)

def pack_from_directory(target_dir):
  datatypes = (bpy.data.images, 
            #    bpy.data.sounds, 
            #    bpy.data.fonts
               )
  target_abs = os.path.abspath(target_dir)

  def is_in_temp(filepath):
    if not filepath:
      return False
    abs_path = os.path.abspath(bpy.path.abspath(filepath))
    try:
      return os.path.commonpath([target_abs, abs_path]) == target_abs
    except ValueError:
      return False

  for collection in datatypes:
    for item in collection:
      if item.packed_file is None and is_in_temp(item.filepath):
        if os.path.exists(bpy.path.abspath(item.filepath)):
          item.pack()

def read_txt(filepath: str) -> str:
    """Read the contents of a text file and return it as a string."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"[AetherBlend] File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()
    
def import_model(
    filepath: str, pack_images: bool = True, disable_bone_shape: bool = False, merge_vertices: bool = False
) -> list[bpy.types.Object]:
    """Import GLTF or FBX. Returns list of imported objects."""
    bone_heuristic = "BLENDER"

    scene_objects = set(bpy.context.scene.objects)
    ext = os.path.splitext(filepath)[1].lower()

    if ext in [".gltf", ".glb"]:
        bpy.ops.import_scene.gltf(
            filepath=filepath,
            import_pack_images=pack_images,
            disable_bone_shape=disable_bone_shape,
            merge_vertices=merge_vertices,
            bone_heuristic=bone_heuristic,
        )
        # Remove glTF garbage collection if present
        garbage_collection = bpy.data.collections.get("glTF_not_exported")
        if garbage_collection:
            bpy.data.collections.remove(garbage_collection)
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=filepath)
    else:
        raise ValueError(f"[AetherBlend] Unsupported file extension: {ext}")

    imported_objs = [obj for obj in bpy.context.scene.objects if obj not in scene_objects]

    return imported_objs
