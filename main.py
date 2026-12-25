# Draw a cozy tabby beside a tipped coffee mug and pawprint trail.
from PIL import Image, ImageDraw
import math
import os


SIZE = 2048
INK = "#332521"


def main():
    image = Image.new("RGB", (SIZE, SIZE), "#f4d7aa")
    draw = ImageDraw.Draw(image)

    def ellipse(box, fill, outline=INK, width=12):
        draw.ellipse(box, fill=fill, outline=outline, width=max(1, width))

    def polygon(points, fill, outline=INK, width=12):
        draw.polygon(points, fill=fill)
        draw.line(points + [points[0]], fill=outline, width=max(1, width), joint="curve")

    def line(points, fill=INK, width=10):
        draw.line(points, fill=fill, width=max(1, width), joint="curve")

    def curve(points, fill=INK, width=12):
        sampled = []
        for i in range(len(points) - 1):
            p0 = points[max(0, i - 1)]
            p1 = points[i]
            p2 = points[i + 1]
            p3 = points[min(len(points) - 1, i + 2)]
            for step in range(16):
                t = step / 16
                t2 = t * t
                t3 = t2 * t
                x = 0.5 * (
                    2 * p1[0]
                    + (-p0[0] + p2[0]) * t
                    + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                    + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3
                )
                y = 0.5 * (
                    2 * p1[1]
                    + (-p0[1] + p2[1]) * t
                    + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                    + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3
                )
                sampled.append((int(x), int(y)))
        sampled.append(points[-1])
        draw.line(sampled, fill=fill, width=max(1, width), joint="curve")

    def rounded(box, radius, fill, outline=INK, width=12):
        draw.rounded_rectangle(
            box, radius=radius, fill=fill, outline=outline, width=max(1, width)
        )

    # Sunlit kitchen wall and a large, simple window.
    draw.rectangle((0, 0, SIZE, 1135), fill="#f1d2a2")
    rounded((160, 175, 745, 770), 32, "#fff0cf", width=20)
    draw.rectangle((195, 210, 710, 735), fill="#a6d7df")
    draw.ellipse((500, 265, 630, 395), fill="#ffe39a")
    draw.rectangle((438, 210, 462, 735), fill="#fff0cf")
    draw.rectangle((195, 460, 710, 485), fill="#fff0cf")
    draw.rectangle((125, 770, 780, 812), fill="#c7834e", outline=INK, width=12)

    # Potted plant at the far right of the wall.
    rounded((1695, 760, 1885, 940), 24, "#ba6544", width=14)
    for pts in [
        [(1790, 780), (1725, 620), (1695, 540)],
        [(1790, 780), (1810, 575), (1880, 475)],
        [(1780, 755), (1740, 545), (1750, 435)],
        [(1800, 750), (1860, 625), (1900, 555)],
    ]:
        curve(pts, "#39734e", 26)
    for box in [
        (1660, 500, 1725, 575),
        (1850, 440, 1915, 525),
        (1715, 405, 1785, 485),
        (1875, 575, 1940, 645),
    ]:
        ellipse(box, "#5b9658", width=8)

    # Baseboard marks a shared floor surface for the cat and mug.
    draw.rectangle((0, 1110, SIZE, 1165), fill="#f1c77f", outline=INK, width=12)
    draw.rectangle((0, 1165, SIZE, SIZE), fill="#c58b55")
    for y in (1320, 1550, 1780, 1990):
        curve(
            [(0, y), (420, y - 15), (840, y + 12), (1260, y - 10), (1660, y + 14), (2048, y)],
            "#ad7247",
            8,
        )

    # Soft cat shadow; striped curled tail behind its body.
    ellipse((285, 1810, 1160, 1915), "#a56e47", outline="#a56e47", width=1)
    curve(
        [(830, 1590), (1035, 1605), (1150, 1705), (1160, 1810),
         (1090, 1880), (1000, 1850), (1035, 1785), (1100, 1785)],
        "#df7d29",
        92,
    )
    curve(
        [(830, 1590), (1035, 1605), (1150, 1705), (1160, 1810),
         (1090, 1880), (1000, 1850), (1035, 1785), (1100, 1785)],
        INK,
        14,
    )
    for pts in [
        [(1035, 1630), (1070, 1680), (1095, 1705)],
        [(1120, 1690), (1150, 1740), (1155, 1770)],
        [(1140, 1810), (1100, 1845), (1075, 1850)],
    ]:
        curve(pts, "#91431f", 24)

    # Large upright orange tabby, centered left.
    ellipse((350, 1080, 1055, 1845), "#e9842e", width=16)
    ellipse((510, 1280, 885, 1795), "#fff0d5", width=10)
    for pts in [
        [(410, 1190), (490, 1245), (530, 1310)],
        [(385, 1370), (475, 1425), (515, 1490)],
        [(390, 1540), (480, 1590), (515, 1660)],
        [(970, 1190), (905, 1250), (875, 1310)],
        [(1020, 1360), (930, 1420), (895, 1490)],
        [(1010, 1530), (925, 1585), (895, 1650)],
    ]:
        curve(pts, "#96451f", 27)

    # Neat planted front paws.
    rounded((515, 1505, 675, 1795), 62, "#e9842e", width=12)
    rounded((775, 1500, 930, 1790), 62, "#e9842e", width=12)
    ellipse((485, 1735, 700, 1840), "#ef9a42", width=12)
    ellipse((755, 1730, 960, 1835), "#ef9a42", width=12)
    for x in (545, 610, 815, 880):
        line([(x, 1780), (x + 4, 1815)], "#894421", 8)

    # Alert ears and broad head with tabby forehead markings.
    polygon([(370, 835), (350, 565), (590, 735)], "#e9842e", width=18)
    polygon([(825, 735), (1050, 555), (1025, 850)], "#e9842e", width=18)
    polygon([(410, 735), (395, 620), (520, 710)], "#e9a28a", width=9)
    polygon([(865, 715), (1005, 615), (985, 770)], "#e9a28a", width=9)
    ellipse((350, 650, 1080, 1390), "#e9842e", width=18)
    for pts in [
        [(480, 700), (520, 785), (520, 850)],
        [(620, 680), (650, 775), (640, 835)],
        [(790, 680), (770, 775), (785, 840)],
        [(930, 710), (890, 800), (900, 850)],
    ]:
        curve(pts, "#98461f", 25)

    # Wide eyes, both pupils turned up-left away from the spill.
    ellipse((465, 900, 665, 1105), "#fff9e9", width=10)
    ellipse((760, 900, 960, 1105), "#fff9e9", width=10)
    ellipse((505, 920, 570, 1020), "#42765d", outline="#264438", width=7)
    ellipse((800, 920, 865, 1020), "#42765d", outline="#264438", width=7)
    ellipse((518, 932, 540, 967), "#fff9e9", outline="#fff9e9", width=1)
    ellipse((813, 932, 835, 967), "#fff9e9", outline="#fff9e9", width=1)
    ellipse((490, 1115, 670, 1245), "#ffe8cb", width=7)
    ellipse((760, 1115, 940, 1245), "#ffe8cb", width=7)
    polygon([(695, 1110), (745, 1110), (720, 1145)], "#bd554a", width=6)
    curve([(720, 1145), (720, 1180), (695, 1195)], INK, 8)
    curve([(720, 1180), (750, 1195)], INK, 8)
    for x, y in [(660, 1170), (680, 1192), (760, 1170), (780, 1192)]:
        ellipse((x - 6, y - 6, x + 6, y + 6), "#694e42", outline="#694e42", width=1)
    for pts in [
        [(630, 1170), (475, 1145), (380, 1115)],
        [(635, 1190), (470, 1195), (390, 1220)],
        [(805, 1170), (965, 1145), (1060, 1115)],
        [(805, 1190), (975, 1195), (1060, 1220)],
    ]:
        curve(pts, "#59443b", 8)

    # One front paw is raised, with visible coffee stains.
    curve([(660, 1465), (680, 1395), (735, 1375), (790, 1415), (805, 1480)], "#e9842e", 48)
    ellipse((670, 1420, 790, 1510), "#ef9a42", width=9)
    ellipse((690, 1470, 770, 1502), "#75402b", outline="#75402b", width=1)
    for x, y in [(680, 1455), (704, 1438), (742, 1435), (770, 1454)]:
        ellipse((x - 12, y - 12, x + 12, y + 12), "#75402b", outline="#75402b", width=1)

    # Mug shadow on the same floor line.
    ellipse((1120, 1785, 1840, 1850), "#a66d43", outline="#a66d43", width=1)

    # Broad, low coffee pool connecting the mug to the pawprint trail.
    ellipse((910, 1645, 1550, 1775), "#70412c", outline="#70412c", width=2)
    for box in [
        (935, 1660, 1000, 1705),
        (1030, 1635, 1090, 1685),
        (1330, 1630, 1390, 1680),
        (1490, 1660, 1550, 1705),
    ]:
        ellipse(box, "#70412c", outline="#70412c", width=2)

    # Five distinct pawprints carry the joke back toward the raised paw.
    def paw(cx, cy, scale):
        r = int(22 * scale)
        ellipse(
            (cx - r, cy - r, cx + r, cy + r),
            "#573323",
            outline="#573323",
            width=2,
        )
        for dx, dy in [(-28, -25), (0, -38), (28, -25)]:
            rr = int(10 * scale)
            x = int(cx + dx * scale)
            y = int(cy + dy * scale)
            ellipse(
                (x - rr, y - rr, x + rr, y + rr),
                "#573323",
                outline="#573323",
                width=2,
            )

    paw(1080, 1585, 1.0)
    paw(1005, 1530, 0.92)
    paw(920, 1580, 0.84)
    paw(845, 1525, 0.76)
    paw(785, 1570, 0.68)

    # Teal mug lies on its side at right. Its handle and smaller, attached
    # coffee-dark opening make the vessel unmistakable.
    curve(
        [(1485, 1475), (1570, 1415), (1660, 1455), (1680, 1550),
         (1650, 1635), (1565, 1645), (1510, 1595)],
        INK,
        52,
    )
    curve(
        [(1485, 1475), (1570, 1415), (1660, 1455), (1680, 1550),
         (1650, 1635), (1565, 1645), (1510, 1595)],
        "#61c0b4",
        27,
    )
    polygon(
        [(1130, 1400), (1455, 1395), (1490, 1665), (1160, 1700)],
        "#238f91",
        width=20,
    )
    # Simple paw motif, with no lettering.
    ellipse((1220, 1470, 1325, 1575), "#f1d899", outline="#f1d899", width=2)
    for x, y in [(1205, 1445), (1238, 1423), (1270, 1425), (1300, 1445)]:
        ellipse((x - 17, y - 17, x + 17, y + 17), "#f1d899", outline="#f1d899", width=2)

    # Compact elliptical opening attached to the mug body's right edge.
    ellipse((1420, 1380, 1510, 1685), "#633b2a", width=14)
    ellipse((1435, 1405, 1490, 1660), "#40271f", outline="#f4d08f", width=7)
    curve([(1445, 1450), (1460, 1435), (1480, 1450)], "#87563c", 8)

    # Spoon and two cubes are drawn after the floor shadows, fully visible.
    ellipse((1170, 1790, 1285, 1840), "#b9c4bf", width=7)
    line([(1270, 1815), (1435, 1880)], "#b9c4bf", 20)
    rounded((1530, 1750, 1625, 1845), 14, "#fff0d1", width=10)
    rounded((1690, 1765, 1785, 1860), 14, "#fff0d1", width=10)
    line([(1548, 1770), (1605, 1824)], "#e3d4b8", 5)
    line([(1708, 1785), (1765, 1839)], "#e3d4b8", 5)

    os.makedirs("/output", exist_ok=True)
    image.resize((1024, 1024), Image.LANCZOS).save("/output/entry.png")


if __name__ == "__main__":
    main()
