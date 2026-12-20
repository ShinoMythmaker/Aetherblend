import os
import tempfile
import zipfile
import shutil

import bpy

def extract_archive(filepath: str) -> tuple[str, str]:
    """Extract a compressed archive into a temporary directory and returns the filepaths of the extracted file and the temp directory"""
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

    archive = [os.path.join(temp_dir, f) for f in os.listdir(temp_dir)]
    return archive[0], temp_dir

def search_for_files(directory: str, file_extensions: tuple[str]) -> list[str]:
    """Search for files with the specified extensions in a directory."""
    found_files = []
    for file in os.listdir(directory):
       if file.endswith(file_extensions):
          found_files.append(os.path.join(directory, file))

    return found_files

def delete_folder(dir: str) -> None:
    """Delete a folder and its contents."""
    if os.path.exists(dir):
        shutil.rmtree(dir)

def pack_from_directory(target_dir):
  """Pack all files from the target directory into Blender's packed files."""
  datatypes = (bpy.data.images, 
            #    bpy.data.sounds, 
            #    bpy.data.fonts
               )

  for collection in datatypes:
    for item in collection:
      item_path = item.filepath
      if item.packed_file is None:
        if os.path.isfile(item_path):
            if item_path.startswith(target_dir):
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
