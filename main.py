from PIL import Image, ImageDraw
import math
import os

# A small, deterministic storybook illustration.  All coordinates are authored
# on a 2048px canvas; the final image is reduced with a high quality filter.
S = 2048
im = Image.new("RGB", (S, S), "#f6dfb8")
d = ImageDraw.Draw(im)

INK = "#382d2b"
CREAM = "#fff1d3"
GREY = "#85817b"
DARK = "#55514f"
WHITE = "#fff9e9"

def ellipse(box, fill, outline=INK, width=12):
    d.ellipse(box, fill=fill, outline=outline, width=width)

def polygon(points, fill, outline=INK, width=12):
    d.polygon(points, fill=fill)
    d.line(points + [points[0]], fill=outline, width=width, joint="curve")

def line(points, fill=INK, width=10, joint="curve"):
    d.line(points, fill=fill, width=width, joint=joint)

def rounded(box, radius, fill, outline=INK, width=12):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def curve(points, fill, width=12):
    # Catmull-Rom interpolation gives stable smooth curves using PIL only.
    out = []
    for i in range(len(points) - 1):
        p0 = points[max(0, i - 1)]
        p1 = points[i]
        p2 = points[i + 1]
        p3 = points[min(len(points) - 1, i + 2)]
        for j in range(18):
            t = j / 18
            t2, t3 = t * t, t * t * t
            x = .5 * ((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
            y = .5 * ((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
            out.append((int(x), int(y)))
    out.append(points[-1])
    d.line(out, fill=fill, width=width, joint="curve")

# Warm cream wall, subtly colored panels.
d.rectangle((70, 65, 1978, 1175), outline="#f9e8ca", width=12)

# Left window with a view of a pale blue morning sky.
rounded((80, 180, 590, 810), 18, "#fff0d2", width=18)
rounded((112, 212, 558, 778), 8, "#a9d7df", width=8)
d.rectangle((120, 220, 550, 770), fill="#b7e0df")

# Right wall picture and leafy plant.
rounded((1510, 190, 1900, 550), 15, "#a76043", width=16)
rounded((1540, 220, 1870, 520), 6, "#d7e6cd", outline="#513c30", width=8)

# Table starts exactly at y=1250: this strong line is the tabletop's back edge.
d.rectangle((0, 1250, S, S), fill="#b5794a")
d.line([(0,1250),(S,1250)], fill=INK, width=14)
for y in [1350, 1515, 1740, 1930]:
    curve([(0,y),(390,y-20),(760,y+13),(1120,y-12),(1510,y+20),(2048,y-8)], "#925537", 9)
for x,y in [(210,1420),(1150,1375),(1860,1810),(490,1900),(1540,2000)]:
    d.ellipse((x,y,x+100,y+18), outline="#925537", width=7)

# Tail curls along the table behind the cat, anchored to the body base.
curve([(905,1600),(1080,1640),(1160,1760),(1100,1870),(970,1900),(900,1840)], DARK, 82)
curve([(905,1600),(1080,1640),(1160,1760),(1100,1870),(970,1900),(900,1840)], GREY, 58)
for x,y in [(1065,1678),(1128,1755),(1090,1822),(1015,1863)]:
    line([(x-25,y-20),(x+25,y+20)], "#484746", 12)

# Cat body is centered well below the table edge, with its lower half on wood.
# The head overlaps the torso, while the torso visibly begins at the tabletop.
ellipse((500, 1255, 1020, 1865), "#918c85", outline="#4b4644", width=10)
# White bib on chest makes a clear seated silhouette.
# Back and flank tabby bands.
for pts in [[(535,1300),(610,1340),(660,1400)],[(500,1410),(590,1450),(640,1510)],[(500,1530),(590,1570),(650,1625)],[(970,1300),(910,1350),(880,1410)],[(1005,1430),(930,1475),(890,1530)],[(1000,1570),(930,1610),(890,1660)]]:
    curve(pts, "#4e4a49", 24)

# Two seated front legs reach down to paws resting on the tabletop.
rounded((590, 1430, 725, 1810), 62, "#918c85", width=12)
rounded((795, 1435, 930, 1810), 62, "#918c85", width=12)
ellipse((565, 1745, 742, 1845), "#a09a91", width=12)
ellipse((780, 1745, 957, 1845), "#a09a91", width=12)
for x in [620,675,835,890]:
    line([(x,1790),(x+3,1820)], "#514b48", 7)

# Big round head overlaps the body at y=1310, so the cat is seated on the table.
# Ears sit behind head, with clear inner pink triangles.
polygon([(490,865),(485,690),(655,785)], "#85817b", width=16)
polygon([(865,785),(1035,685),(1025,865)], "#85817b", width=16)
polygon([(527,820),(520,735),(605,790)], "#df9b91", outline="#604844", width=8)
polygon([(908,790),(995,730),(986,820)], "#df9b91", outline="#604844", width=8)
ellipse((460, 710, 1060, 1310), GREY, width=14)
ellipse((565, 915, 705, 1075), WHITE, width=8)
ellipse((820, 915, 960, 1075), WHITE, width=8)
ellipse((615, 950, 675, 1045), "#3f7d5a", outline="#2e4a3a", width=6)
ellipse((870, 950, 930, 1045), "#3f7d5a", outline="#2e4a3a", width=6)
ellipse((638, 968, 658, 1000), WHITE, outline=WHITE, width=2)
ellipse((893, 968, 913, 1000), WHITE, outline=WHITE, width=2)
# Face blaze and cheeks.
ellipse((485, 1100, 635, 1210), "#ded8ca", outline="#514846", width=6)
ellipse((890, 1090, 1035, 1205), "#ded8ca", outline="#514846", width=6)
# Forehead stripes.
curve([(760,760),(745,825),(765,865)], "#504b49", 20)
curve([(685,780),(670,840),(690,880)], "#504b49", 16)
curve([(835,780),(855,840),(835,880)], "#504b49", 16)
# Huge innocent green eyes, pupils shifted up and right.
curve([(555,925),(625,895),(710,915)], "#514744", 16)
curve([(815,910),(900,890),(970,920)], "#514744", 16)
# Nose, smile, muzzle dots and fine whiskers.
polygon([(742,1082),(780,1082),(761,1110)], "#dc827d", outline="#60413e", width=6)
curve([(761,1110),(758,1140),(730,1152)], "#574642", 7)
curve([(761,1140),(792,1152)], "#574642", 7)
for x,y in [(690,1130),(710,1150),(810,1130),(830,1150)]:
    d.ellipse((x-5,y-5,x+5,y+5), fill="#675754")
for pts in [[(660,1140),(485,1115),(400,1090)],[(660,1160),(475,1160),(390,1170)],[(860,1140),(1035,1115),(1120,1090)],[(860,1160),(1040,1165),(1125,1185)]]:
    curve(pts, "#594c48", 7)

# Raised front paw on the white bib, deliberately marked with coffee paw print.
ellipse((718, 1410, 814, 1495), "#704538", outline="#4a3831", width=5)
for x,y in [(710,1400),(740,1378),(779,1378),(808,1400)]:
    ellipse((x-16,y-16,x+16,y+16), "#704538", outline="#4a3831", width=4)

# Fallen red mug, lying on its side to the right of the cat.
# Handle is placed behind the body.
# Rotated vessel rendered as a tilted polygon with a broad oval opening.
polygon([(1405,1430),(1450,1365),(1715,1420),(1760,1588),(1715,1650),(1440,1585)], "#c7473e", width=18)
curve([(1490,1410),(1555,1450),(1600,1510),(1655,1540)], "#f2c878", 12)
ellipse((1650, 1525, 1680, 1555), "#f2c878", outline="#f2c878", width=3)

# Coffee puddle spreads leftward under the tipped mug, with small splashes.
for x,y,r in [(1180,1575,22),(1260,1555,16),(1320,1570,12),(1455,1568,18),(1545,1582,24)]:
    ellipse((x-r,y-r,x+r,y+r), "#57362c", outline="#3d2b27", width=5)
# Paw-print trail from spill toward the cat.
def paw(cx, cy, scale=1):
    r = int(15*scale)
    ellipse((cx-r,cy-r,cx+r,cy+r), "#57362c", outline="#3d2b27", width=4)
    for dx,dy in [(-25,-25),(0,-34),(25,-25)]:
        rr = int(9*scale)
        ellipse((cx+dx*scale-rr,cy+dy*scale-rr,cx+dx*scale+rr,cy+dy*scale+rr), "#57362c", outline="#3d2b27", width=3)
paw(1090,1640,.9)
paw(1015,1590,.75)
paw(950,1645,.65)

# Steam curls above the mug, plus spoon and sugar cubes on the table.
curve([(1480,1320),(1455,1270),(1490,1225),(1465,1170)], "#fff4df", 13)
curve([(1530,1315),(1560,1260),(1525,1210),(1555,1165)], "#fff4df", 13)
line([(1210,1770),(1390,1835),(1490,1810)], "#73543b", 18)
rounded((1620, 1775, 1710, 1865), 12, "#fff0cb", width=10)
rounded((1725, 1810, 1815, 1900), 12, "#fff0cb", width=10)
line([(1635,1800),(1695,1840)], "#dbcba8", 5)
line([(1740,1835),(1800,1875)], "#dbcba8", 5)

# A couple of tiny splash marks and cozy highlights.
curve([(1080,1530),(1055,1500),(1075,1470)], "#604033", 10)
curve([(1115,1540),(1140,1510),(1125,1480)], "#604033", 10)
ellipse((515, 755, 540, 780), "#b6ada2", outline="#b6ada2", width=2)

# Supersampled contours remain bold and clean at delivery size.
os.makedirs("/output", exist_ok=True)
im.resize((1024,1024), Image.LANCZOS).save("/output/entry.png")
