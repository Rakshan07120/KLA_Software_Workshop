import math
from typing import List,Tuple
import json

def hexagon_vertices(cx,cy,a):
    return [(cx+a*math.cos(math.randians(60*i)),cy+a*math.sin(math.randians(60*i))) for i in range(6)]

def hex_intersects_rect(cx,cy,a,rx,ry,rw,rh):
    r_height=(math.sqrt(3)/2)*a
    if cx+a<rx or cx-a>rx+rw:
        return False
    if cy+r_height<ry or cy-r_height>ry+rh:
        return False
    closest_x=max(rx,min(cx,rx+rw))
    closest_y=max(ry,min(cy,ry+rh))
    dx=abs(closest_x-cx)
    dy=abs(closest_y-cy)
    if dx>a or dy>r_height:
        return False
    return (math.sqrt(3)*dx+dy)<=(math.sqrt(3)*a)

def cover_rectangle(x,y,w,h,a,search_steps=20):
    if w<=0 or h<=0 or a<=0:
        return []
    dx=1.5*a
    dy=math.sqrt(3)*a
    half_dy=dy/2.0
    best_centers=None
    for ix in range(search_steps):
        offset_x=(ix/search_steps)*dx
        for iy in range(search_steps):
            offset_y=(iy/search_steps)*dy
            col_start=math.floor((x-a-offset_x)/dx)
            col_end=math.ceil((x+w+a-offset_x)/dx)
            current_centers=[]
            for col in range(col_start,col_end+1):
                cx=offset_x+col*dx
                col_y_shift=half_dy if (col%2!=0) else 0.0
                row_start=math.floor((y-half_dy-offset_y-col_y_shift)/dy)
                row_end=math.ceil((y+h+half_dy-offset_y-col_y_shift)/dy)
                for row in range(row_start,row_end+1):
                    cy=offset_y+col_y_shift+row*dy
                    if hex_intersects_rect(cx,cy,a,x,y,w,h):
                        current_centers.append([round(cx,6),round(cy,6)])
            if best_centers is None or len(current_centers)<len(best_centers):
                best_centers=current_centers
    return best_centers

f=open('Input/Milestone1_input.json')
g=open('Output/Milestone1_output.json','w')
d=json.load(f)
l1=[]
for i in d:
    l=[]
    for j in i['care_areas']:
        rx,ry,rw,rh=j[0],j[1],j[2],j[3]
        a=i['side']
        centers=cover_rectangle(rx,ry,rw,rh,a)
        l.extend(centers)
    l1.append(l)
json.dump(l1,g)
f.close()
g.close()