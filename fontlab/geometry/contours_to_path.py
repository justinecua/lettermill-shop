from pathops import Path


def contours_to_path(contours):
    path = Path()
    for contour in contours:
        path.moveTo(*contour["start"])
        for segment in contour["segments"]:
            if segment[0] == "L":
                path.lineTo(*segment[1])
            else:
                path.cubicTo(*segment[1], *segment[2], *segment[3])
        if contour["closed"]:
            path.close()
    return path
