import substance_painter
from math import log2
from os import startfile

def GetExportPresetFromShaderType(ShaderType):
    ExportPresets = {
        "Unreal Engine Packed" : "Unreal Engine 4 (Packed)",
        "Unreal Engine Packed (SSS)" : "Unreal Engine 4 SSS (Packed)"
    }

    ExportPresetName = ExportPresets.get(ShaderType)
    if ExportPresetName is None:
        substance_painter.logging.log(substance_painter.logging.ERROR, "Validation Exporter", f"No preset for specified shader type {ShaderType}")
    return ExportPresetName


def BuildExportConfig(TextureSetName, ShaderType, ExportPath):
    TextureSet = substance_painter.textureset.TextureSet.from_name(TextureSetName)
    TextureSetStack = TextureSet.get_stack()

    ExportPresetName = GetExportPresetFromShaderType(ShaderType)
    ExportPresetID = substance_painter.resource.ResourceID("custom_lib", ExportPresetName)

    Resolution = TextureSet.get_resolution()
    Resolution = [log2(Resolution.width), log2(Resolution.height)]

    ExportConfig = {
    "exportShaderParams": False,
    "exportPath": ExportPath,
    "defaultExportPreset" : ExportPresetID.url(),
    "exportList": [
        {
            "rootPath": str(TextureSetStack)
        }
        ],
    "exportParameters": [
        {
            "parameters": {
                "fileFormat" : "png",
                "bitDepth" : "8",
                "paddingAlgorithm": "infinite",
                "sizeLog2" : Resolution
            }
        }]
    }
    return ExportConfig


def OpenExplorerAtGivenPath(path):
    startfile(path)



def ExportTextures(TextureSetName, ShaderType, ExportPath):
    if not substance_painter.project.is_open():
        return
    
    ExportConfig = BuildExportConfig(TextureSetName, ShaderType, ExportPath)

    substance_painter.logging.log(substance_painter.logging.INFO, "Validation Exporter", "Exporting textures...")
    ExportResult = substance_painter.export.export_project_textures(ExportConfig)


    # In case of error, display a human readable message:
    if ExportResult.status == substance_painter.export.ExportStatus.Success:
        OpenExplorerAtGivenPath(ExportPath)
    else:
        substance_painter.logging.log(substance_painter.logging.WARNING, "Validation Exporter", ExportResult.message)

    # Display the details of what was exported:
    for k,v in ExportResult.textures.items():
        substance_painter.logging.log(substance_painter.logging.INFO, "Validation Exporter", f"Stack {k}:")
        
        for exported in v:
            substance_painter.logging.log(substance_painter.logging.INFO, "Validation Exporter", f"Stack {k}:")
           