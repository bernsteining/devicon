from pathlib import Path

# icons from https://github.com/devicons/devicon/tree/master/icons
# removed .eps files that take too much place (`fd -e eps --exec rm {}`)
svgs = [p for p in Path("icons").rglob("*") if p.is_file()]

typst = "#let icons = (\n"

for svg in svgs:
    typst += f"\t{svg.stem}: \"{str(svg)}\",\n"

typst += ")\n"

typst += """
#let devicon(name, size: auto) = {
  if name in icons {
    image(icons.at(name), width: size)
  } else {
    panic("Icon '" + name + "' not found in devicon.")
  }
}"""

print(typst)