python3 <<'PY'
import xml.etree.ElementTree as ET
from pathlib import Path

world = Path ("worlds/jubilee_world.sdf")
mesh = Path ("models/jubilee/meshes/2024-gmc-sierra-1500-at4x/source/2024_gmc_sierra_1500_at4x (1).glb").resolve ()

assert mesh.exists (), "Mesh not found"

tree = ET.parse (world)
root = tree.getroot ()

visual = root.find (".//model[@name='vehicle_blue']/link[@name='chassis']/visual")

assert visual is not None, "Chassis not found"

geometry = visual.find ("geometry")
geometry.clear ()

mesh_element = ET.SubElement (geometry, "mesh")
ET.SubElement (mesh_element, "uri").text = mesh.as_uri ()
ET.SubElement (mesh_element, "scale").text = "0.4 0.4 0.4"

material = visual.find ("material")

if material is not None:
    visual.remove (material)

ET.indent (tree, space = "    ")
tree.write (world, encoding = "utf-8", xml_declaration = True)

print ("Jubilee visual geometry configured successfully.")
PY