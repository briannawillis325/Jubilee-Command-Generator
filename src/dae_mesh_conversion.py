python3 <<'PY'
import xml.etree.ElementTree as ET
from pathlib import Path

path = "worlds/jubilee_world.sdf"
tree = ET.parse (path)

visual = tree.getroot ().find (".//model[@name='vehicle_blue']/link[@name='chassis']/visual")

geometry = visual.find ("geometry")
geometry.clear ()

mesh = ET.SubElement (geometry, "mesh")

ET.SubElement (mesh, "uri").text = Path ("models/jubilee/meshes/jubilee.dae").resolve ().as_uri ()
ET.SubElement (mesh, "scale").text = "0.4 0.4 0.4"

material = visual.find ("material")

if material is not None:
    visual.remove (material)

ET.indent (tree, space = "    ")
tree.write (path, encoding = "utf-8", xml_declaration = True)

print ("Jubilee DAE mesh configured successfully.")
PY