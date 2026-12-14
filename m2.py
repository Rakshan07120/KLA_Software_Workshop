import math
import json

def hexagon_vertices(cx,cy,a):
    return [(cx+a*math.cos(math.radians(60*i)),cy+a*math.sin(math.radians(60*i))) for i in range(6)]

def hex_intersects_rect(cx,cy,a,rx,ry,rw,rh):
    r_height=(math.sqrt(3)/2)*a
    eps=1e-9*max(1,a)+4*math.ulp(max(abs(cx),abs(cy),abs(rx),abs(ry),1))
    if cx+a<rx-eps or cx-a>rx+rw+eps:
        return False
    if cy+r_height<ry-eps or cy-r_height>ry+rh+eps:
        return False
    closest_x=max(rx,min(cx,rx+rw))
    closest_y=max(ry,min(cy,ry+rh))
    dx=abs(closest_x-cx)
    dy=abs(closest_y-cy)
    if dx>a+eps or dy>r_height+eps:
        return False
    return (math.sqrt(3)*dx+dy)<=(math.sqrt(3)*a)+2*eps

def cover_rectangle(x,y,w,h,a,offset_x,offset_y):
    if w<=0 or h<=0 or a<=0:
        return set()
    dx=1.5*a
    dy=math.sqrt(3)*a
    half_dy=dy/2.0
    col_start=math.ceil((x-a-offset_x)/dx-1e-10)
    col_end=math.floor((x+w+a-offset_x)/dx+1e-10)
    current_centers=set()
    for col in range(col_start,col_end+1):
        cx=offset_x+col*dx
        col_y_shift=half_dy if col%2 else 0.0
        row_start=math.ceil((y-half_dy-offset_y-col_y_shift)/dy-1e-10)
        row_end=math.floor((y+h+half_dy-offset_y-col_y_shift)/dy+1e-10)
        for row in range(row_start,row_end+1):
            cy=offset_y+col_y_shift+row*dy
            if hex_intersects_rect(cx,cy,a,x,y,w,h):
                current_centers.add((col,row))
    return current_centers

def cover_care_areas(care_areas,a,search_steps=20):
    dx=1.5*a
    dy=math.sqrt(3)*a
    half_dy=dy/2
    best_centers=None
    estimate=sum(w*h/(2.598076211*a*a)+2*(w+h)/a+4 for x,y,w,h in care_areas)
    search_steps=min(search_steps,max(1,int(math.sqrt(300000/max(1,estimate)))))
    for ix in range(search_steps):
        offset_x=ix/search_steps*dx
        for iy in range(search_steps):
            offset_y=iy/search_steps*dy
            current_centers=set()
            for x,y,w,h in care_areas:
                current_centers.update(cover_rectangle(x,y,w,h,a,offset_x,offset_y))
                if best_centers is not None and len(current_centers)>=len(best_centers):
                    break
            if best_centers is None or len(current_centers)<len(best_centers):
                best_centers=current_centers
                best_x,best_y=offset_x,offset_y
    return [[best_x+col*dx,best_y+row*dy+(half_dy if col%2 else 0)] for col,row in sorted(best_centers)]

f=open('Input/Milestone2_input.json')
g=open('Output/Milestone2_output.json','w')
d=json.load(f)
l1=[]
for i in d:
    a=i['side']
    e=i.get('stage_error',0)
    a=a-2*e/math.sqrt(3)
    l=cover_care_areas(i['care_areas'],a)
    l1.append(l)
json.dump(l1,g)