import viz
import vizshape
import vizcam
import vizact

# =====================
# START
# =====================
viz.go()
viz.mouse.setVisible(True)
viz.clearcolor(0.9,0.9,0.9)

# Gaisma
light = viz.addLight()
light.setEuler(0,90,0)
light.intensity(1.5)

# =====================
# KAMERA + WASD
# =====================
walk = vizcam.WalkNavigate(
    forward='w',
    backward='s',
    left='a',
    right='d',
    moveScale=2.0
)
viz.cam.setHandler(walk)

viz.MainView.setPosition(0,1.6,-4)
viz.MainView.lookAt([0,1.2,0])

# =====================
# GALDS
# =====================
table = vizshape.addBox(size=[3,0.2,2])
table.setPosition(0,0.9,0)
table.color(0.6,0.4,0.25)

TABLE_TOP_Y = 1.0

# =====================
# KRŪZE (KONTEINERS)
# =====================
cup = vizshape.addCylinder(
    height=0.5,
    radius=0.25,
    slices=24
)
cup.setPosition(0.5, TABLE_TOP_Y + 0.25, 0)
cup.color(1,1,1)

# ļaujam uzklikšķināt
cup.enable(viz.INTERSECT_INFO_OBJECT)

# =====================
# CUKURA GABALIŅŠ
# =====================
sugar = vizshape.addBox(size=[0.15,0.15,0.15])
sugar.setPosition(-0.5, TABLE_TOP_Y + 0.075, 0)
sugar.color(1,1,1)
sugar.enable(viz.INTERSECT_INFO_OBJECT)

# =====================
# PICK-UP SISTĒMA
# =====================
holdingSugar = False
sugarInCup = False

def updateHeldSugar():
    if holdingSugar:
        camPos = viz.MainView.getPosition()
        camDir = viz.MainView.getMatrix().getForward()
        sugar.setPosition(
            camPos[0] + camDir[0]*1.2,
            camPos[1] + camDir[1]*1.2 - 0.3,
            camPos[2] + camDir[2]*1.2,
            viz.ABS_GLOBAL
        )

vizact.onupdate(0, updateHeldSugar)

def onMouseDown(button):
    global holdingSugar, sugarInCup

    if button != viz.MOUSEBUTTON_LEFT:
        return

    picked = viz.pick()

    # =====================
    # JA TURAM CUKURU
    # =====================
    if holdingSugar:

        # klikšķis uz krūzes → cukurs krūzē
        if picked == cup:
            sugar.setPosition(
                cup.getPosition()[0],
                cup.getPosition()[1] + 0.1,
                cup.getPosition()[2],
                viz.ABS_GLOBAL
            )
            holdingSugar = False
            sugarInCup = True
            print("CUKURS ILIKTS KRŪZĒ")
            return

        # klikšķis citur → noliek uz galda
        sugar.setPosition(
            0,
            TABLE_TOP_Y + 0.075,
            0,
            viz.ABS_GLOBAL
        )
        holdingSugar = False
        print("CUKURS NOLIKTS")
        return

    # =====================
    # PACELT CUKURU
    # =====================
    if picked == sugar and not sugarInCup:
        holdingSugar = True
        print("CUKURS PACELTS")

viz.callback(viz.MOUSEDOWN_EVENT, onMouseDown)

print("READY – pacel cukuru un klikšķini uz krūzes")
