import maya.cmds as cmds

print("Spawn a polyCube via VScode")

cube = cmds.polyCube(name = "myCube", width=1, height=2, subdivisionsX=2, subdivisionsY=1)

cmds.move(0, 5, 0, cube)

x = cmds.getAttr("myCube.translateX")
y = cmds.getAttr("myCube.translateY")
z = cmds.getAttr("myCube.translateZ")

print(f"My Attributes -> x:{x} y:{y} z:{z}")
attribs = cmds.listAttr(cube)

print(str(attribs))
for attrib in attribs:
    value = cmds.getAttr(f"{cube}.{attrib}")
    print(cube + '.' + str(attrib), ': ', str(value))

