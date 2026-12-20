"""Bundle exact templates for local downloads without a backend."""
import json
from airl import ROOT, VARIANTS, identifier, policy

def bundle():
    catalog = {v: {"policy": policy(v),
                   "text": (ROOT / "licenses" / (identifier(v) + ".txt")).read_text("utf-8")}
               for v in VARIANTS}
    return "const catalog = " + json.dumps(catalog, indent=2) + ";\n"

if __name__ == "__main__":
    (ROOT / "docs/catalog.js").write_text(bundle(), encoding="utf-8")
