"""Verify the installed retry parameters against X4's packed trade routine."""
from copy import deepcopy
from pathlib import Path
import sys
from lxml import etree as XML

game = Path(r"D:\SteamLibrary\steamapps\common\X4 Foundations")
upstream = game / "extensions/v1024_logistics_optimization"
fix = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "renab_logistics_retry"
script = "aiscripts/trade.find.commander.xml"

def packed(name):
    for cat in sorted(game.glob("[0-9][0-9].cat"), reverse=True):
        offset = 0
        for line in cat.read_text(encoding="utf-8-sig").splitlines():
            path, size, _, _ = line.rsplit(" ", 3)
            if path == name:
                with cat.with_suffix(".dat").open("rb") as stream:
                    stream.seek(offset)
                    return XML.fromstring(stream.read(int(size)))
            offset += int(size)
    raise FileNotFoundError(name)

dep = XML.parse(str(fix / "content.xml")).find("dependency")
mod = XML.parse(str(upstream / "content.xml")).getroot()
assert dep.get("id") == mod.get("id") and dep.get("optional") == "false"
assert int(mod.get("version")) >= int(dep.get("version"))
root = packed(script)
patch, = XML.parse(str(fix / script)).findall("replace")
selector = patch.get("sel")
assert not root.xpath(selector)
changes = [x for x in XML.parse(str(upstream / script)).findall("replace")
           if x.get("sel").endswith(("param[@name='Min']", "param[@name='Max']"))]
assert len(changes) == 2
for change in changes:
    node, = root.xpath(change.get("sel"))
    node.getparent().replace(node, deepcopy(change[0]))
call, = root.xpath("/aiscript/attention/actions/run_script[@name=\"'move.idle'\"]")
def params():
    return [(p.get("name"), p.get("value")) for p in call.findall("param")]
assert params() == [("Min", "15s"), ("Min", "30s")]
attr, = root.xpath(selector)
attr.getparent().set(attr.attrname, patch.text)
assert params() == [("Min", "15s"), ("Max", "30s")]
assert not root.xpath(selector)
print("PASS", fix, mod.get("version"), params(), "one corrected attribute, no match on vanilla or corrected script")
