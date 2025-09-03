from pathlib import Path

# icons from https://github.com/devicons/devicon/tree/master/icons
# removed .eps files that take too much place (`fd -e eps --exec rm {}`)
svgs = [p for p in Path("icons").rglob("*") if p.is_file()]

typst = "#let icons = (\n"

for svg in svgs:
    typst += f"\t{svg.stem}: image(\"{str(svg)}\"),\n"

typst += ")\n"

typst += """
#let devicon(name) = {
	if name in icons {
		icons.at(name)
	} else {
		panic("Icon '" + name + "' not found in devicons")
	}
}"""

print(typst)