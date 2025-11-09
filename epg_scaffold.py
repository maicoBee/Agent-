
# Beispiel-Skill: EPG-Gerüst erzeugen (nur Platzhalter)
from ..tools.files import write_text

def build_epg_stub(output_dir: str = "out/epg"):
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<tv generator-info-name="FuturaLocal">
  <channel id="demo.channel.de">
    <display-name>Demo Channel DE</display-name>
  </channel>
  <programme start="20251109120000 +0100" stop="20251109130000 +0100" channel="demo.channel.de">
    <title lang="de">Test Sendung</title>
    <desc lang="de">Nur ein Platzhalterprogramm.</desc>
  </programme>
</tv>
"""
    return write_text(f"{output_dir}/epg.xml", xml)
