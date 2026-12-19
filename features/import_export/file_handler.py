import bpy

class AETHER_FH_meddle_import(bpy.types.FileHandler):
    bl_idname = "aether.file_handler_meddle_import"
    bl_label = "File Handler for Meddle Imports"
    bl_import_operator = "aether.import_export_import_character"
    bl_file_extensions = ".meddle"

    @classmethod
    def poll_drop(cls, context):
        return (context.area and context.area.type == 'VIEW_3D')


def register():
    bpy.utils.register_class(AETHER_FH_meddle_import)

def unregister():
    bpy.utils.unregister_class(AETHER_FH_meddle_import)