from pathops import Path


def circle(cx, cy, radius):
    k = 0.5523 * radius
    path = Path()
    path.moveTo(cx + radius, cy)
    path.cubicTo(cx + radius, cy + k, cx + k, cy + radius, cx, cy + radius)
    path.cubicTo(cx - k, cy + radius, cx - radius, cy + k, cx - radius, cy)
    path.cubicTo(cx - radius, cy - k, cx - k, cy - radius, cx, cy - radius)
    path.cubicTo(cx + k, cy - radius, cx + radius, cy - k, cx + radius, cy)
    path.close()
    return path
