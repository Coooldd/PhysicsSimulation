from vector2 import Vector2

def PointOnBox(p, bPos, bWidth, bHeight):
    if bPos.x <= p.x <= bPos.x+bWidth:
        if bPos.y <= p.y <= bPos.y+bHeight:
            return True
    return False