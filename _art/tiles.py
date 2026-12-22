"""One 160 by 90 scene per project and post. Run `python3 _art/tiles.py` for all, or name the ones to redraw."""
import math, random, sys
import numpy as np
from pixels import *

# ---------------------------------------------------------------- drone over a flood
def drone():
    t=Canvas(); t.sky([(0,'sky0'),(20,'sky1'),(34,'sky2'),(46,'sky3')],62); t.stars(46,30); t.cloud(6,9); t.cloud(118,20); t.cloud(108,6)
    for x in range(160):
        h=56-int(4*np.sin(x/19+1)+2*np.sin(x/7)); t.rect(x,h,1,10,'hillfar')
        h=60-int(2*np.sin(x/13+3)); t.rect(x,h,1,8,'hillmid')
    # beam first, so objects sit on it
    for y in range(24,58):
        half=2+(y-24)*.46; t.dith(80-half,y,2*half,1,'beam',.5 if y%2 else .25)
    def house(x,w,top,roof,wall,walls,eave=3):
        h=w//2+eave
        for i in range(12):
            a=int((11-i)*(w/2+eave)/12); t.rect(x+w//2-(w//2+eave)+a,top+i,2*(w//2+eave)-2*a,1,roof if i%3 else roof+'d' if roof+'d' in IDX else roof)
        t.rect(x,top+12,w,24,wall); t.rect(x+w-4,top+12,4,24,walls)
        t.rect(x+5,top+15,6,6,'win'); t.rect(x+8,top+15,1,6,walls); t.rect(x+w-14,top+15,6,6,'win'); t.rect(x+w-11,top+15,1,6,walls)
    house(10,34,48,'copper','stone','stoned'); house(60,42,50,'red','stone','stoned'); house(122,30,54,'b1','stone','stoned')
    t.water(74)
    for x,w in((8,38),(58,46),(120,34)): t.rect(x,74,w,1,'rivh'); t.dith(x,75,w,3,'rivh',.3)
    t.rect(51,46,2,28,'rail'); t.rect(47,49,10,1,'rail'); t.line(0,44,51,49,'rail'); t.line(53,49,160,40,'rail')
    # tree tops
    t.circ(112,70,5,'hill'); t.circ(108,72,3,'hilld'); t.circ(115,68,2,'hilll')
    # person on the roof, waving
    t.rect(80,41,3,3,'skin'); t.rect(80,40,3,1,'hair'); t.rect(79,44,5,4,'gold'); t.rect(80,48,1,2,'suit'); t.rect(82,48,1,2,'suit'); t.line(84,44,86,40,'skin'); t.px(78,45,'skin')
    # detection box
    x0,y0,x1,y1=73,36,91,52
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for i in range(5): t.px(x+dx*i,y,'red'); t.px(x,y+dy*i,'red')
    t.rect(93,35,26,7,'red'); t.text(95,36,'PERSON','white')
    # drone
    X,Y=80,16
    for sx in(-1,1):
        t.line(X+sx*5,Y+1,X+sx*17,Y-1,'ink',2); t.rect(X+sx*17-1,Y-4,3,4,'grey'); t.rect(X+sx*17-9,Y-5,19,1,'botl'); t.rect(X+sx*17-5,Y-5,11,1,'grey')
        t.line(X+sx*5,Y+4,X+sx*8,Y+8,'white'); t.rect(X+sx*8-2,Y+8,5,1,'ink')
    t.rr(X-7,Y-2,15,6,'ink',1); t.rect(X-5,Y-4,11,3,'white'); t.rect(X-5,Y-2,11,1,'cloudsh'); t.rect(X-1,Y+3,3,3,'grey'); t.px(X,Y+5,'red'); t.px(X-6,Y,'liq'); t.px(X+6,Y,'red')
    return t
# ---------------------------------------------------------------- quik: the parcel text is bait
def quik():
    t=Canvas(); t.sky([(0,'sky1'),(26,'sky2'),(50,'sky3'),(74,'sky4')],90); t.cloud(4,14); t.cloud(116,58); t.cloud(-8,62,True)
    X,Y,W=50,8,56; t.rr(X,Y,W,100,'ink',4); t.rr(X+3,Y+5,W-6,90,'scr',2); t.rect(X+22,Y+2,12,1,'grey')
    t.rect(X+6,Y+9,3,1,'botl'); t.rect(X+6,Y+11,3,1,'botl'); t.rr(X+13,Y+8,33,6,'scr2',2); t.rect(X+17,Y+10,14,1,'grey')
    def row(y,ghost=False):
        t.circ(X+11,y+5,4,'gold'); t.rect(X+10,y+3,3,2,'white'); t.rect(X+9,y+6,5,2,'white'); t.rect(X+19,y+2,14,2,'botl'); t.rect(X+19,y+6,20,1,'grey'); t.rect(X+44,y+2,4,1,'grey'); t.rect(X+45,y+5,2,2,'gold')
        if ghost:
            for yy in range(y,y+11):
                for xx in range(X+4,X+W-4):
                    if (xx+yy)%2: t.px(xx,yy,'scr')
    row(Y+19); row(Y+33,True)
    # the flagged one
    y=Y+48; t.rect(X+3,y,W-6,17,'redd'); t.rect(X+3,y,2,17,'red'); t.circ(X+11,y+8,4,'red'); t.rect(X+11,y+5,1,4,'white'); t.px(X+11,y+10,'white')
    t.rect(X+19,y+4,20,2,'white'); t.rect(X+19,y+8,26,1,'pink'); t.rect(X+19,y+11,17,1,'pink')
    row(Y+69)
    # hook, line and parcel
    hx=131; t.rect(hx,0,1,26,'grey'); t.rect(hx-1,26,3,2,'grey')
    for x,y in((hx,28),(hx,29),(hx,30),(hx,31),(hx,32)): t.px(x,y,'ink'); t.px(x+1,y,'ink')
    bx,by=119,33; t.rect(bx,by,26,20,'box'); t.rect(bx,by,26,1,'sand'); t.rect(bx+20,by,6,20,'boxd'); t.rect(bx,by+19,26,1,'boxd'); t.rect(bx+11,by,4,20,'sand'); t.rect(bx+3,by+12,6,5,'white'); 
    for i in(3,5,6,8): t.rect(bx+i,by+13,1,3,'ink')
    for x,y in((hx,53),(hx,54),(hx,55),(hx,56),(hx-1,57),(hx-2,58),(hx-3,58),(hx-4,58),(hx-5,57),(hx-6,56),(hx-6,55),(hx-7,54)): t.px(x,y,'ink'); t.px(x+1,y,'ink')
    t.px(hx-5,54,'ink')
    return t
# ---------------------------------------------------------------- jailvax: a robot gets its shot
def jailvax():
    t=Canvas(bg='wall'); 
    for y in range(0,90,15): t.rect(0,y,160,1,'walld')
    for y in range(0,90,15):
        for x in range((y//15%2)*12,160,24): t.rect(x,y,1,15,'walld')
    t.rect(0,80,160,10,'b0'); t.rect(0,80,160,1,'b0d')
    # escalating chat bubbles
    for x,y,w,h,k,kd in((6,60,18,11,'white','cardl'),(16,44,22,12,'white','cardl'),(28,26,26,13,'goldl','goldd'),(12,6,34,15,'red','redd')):
        t.rr(x,y,w,h,k,2); t.rect(x+3,y+h,3,1,k); t.rect(x+3,y+h+1,2,1,k); t.rect(x+4,y+3,w-9,1,kd if k!='red' else 'white'); t.rect(x+4,y+6,w-13,1,kd if k!='red' else 'white')
        if h>13: t.rect(x+4,y+9,w-10,1,'white')
    # robot
    X,Y=70,14; t.rect(X+17,Y-7,2,7,'botd'); t.circ(X+18,Y-9,2,'red')
    t.rr(X,Y,37,27,'bot',2); t.rect(X+31,Y+2,6,23,'botd'); t.rect(X+2,Y,33,1,'botl'); t.rect(X-3,Y+9,3,8,'botd'); t.rect(X+37,Y+9,3,8,'botd')
    t.rr(X+4,Y+5,27,14,'scr',1)
    for ex in(X+10,X+21): t.rect(ex,Y+8,5,6,'white'); t.rect(ex+3,Y+10,2,3,'ink')
    t.line(X+9,Y+6,X+14,Y+7,'white'); t.line(X+21,Y+7,X+26,Y+6,'white')
    for i,x in enumerate(range(X+10,X+26,2)): t.rect(x,Y+22+(i%2),2,1,'ink')
    t.rect(X+13,Y+27,11,3,'botd'); t.rr(X+3,Y+30,31,33,'bot',2); t.rect(X+28,Y+32,6,30,'botd'); t.rect(X+5,Y+30,27,1,'botl')
    t.rr(X+9,Y+36,17,12,'botl',1); t.rect(X+11,Y+38,3,3,'liq'); t.rect(X+16,Y+38,8,1,'botd'); t.rect(X+16,Y+40,6,1,'botd'); t.rect(X+11,Y+44,13,1,'botd')
    t.rr(X-6,Y+32,8,24,'botd',2); t.rr(X-6,Y+56,8,6,'bot',1)
    t.rr(X+36,Y+32,9,22,'bot',2); t.rect(X+42,Y+33,3,20,'botd'); t.rr(X+36,Y+54,9,6,'bot',1)
    t.rect(X+8,Y+63,7,4,'botd'); t.rect(X+22,Y+63,7,4,'botd')
    # plaster on the arm
    t.rr(X+35,Y+37,11,5,'sand',1); t.rect(X+39,Y+38,3,3,'white')
    # syringe
    sx,sy=X+47,Y+46; t.rect(sx,sy,7,1,'grey'); t.rect(sx+7,sy-1,2,3,'grey'); t.rr(sx+9,sy-3,20,7,'white',1); t.rect(sx+10,sy-1,12,4,'liq'); t.rect(sx+10,sy-2,18,1,'botl')
    for i in range(12,27,3): t.rect(sx+i,sy-3,1,2,'grey')
    t.rect(sx+29,sy-5,2,11,'botd'); t.rect(sx+31,sy,7,1,'grey'); t.rect(sx+38,sy-3,2,7,'botd')
    return t
# ---------------------------------------------------------------- openrole: agents sort, a person presses send
def openrole():
    t=Canvas(bg='wall'); r=random.Random(11); gold={(1,0),(5,2),(8,1)}
    for j in range(3):                                                    # the pile
        for i in range(10):
            x=4+i*15+(j%2)*3; y=3+j*13+r.randrange(0,2)
            if x>150: continue
            g=(i,j) in gold
            t.rect(x+1,y+1,12,10,'walld'); t.rect(x,y,12,10,'gold' if g else 'card'); t.px(x+5,y-1,'red' if g else 'cardl'); t.px(x+6,y-1,'red' if g else 'cardl')
            for q in(2,4,6): t.rect(x+2,y+q,r.choice([5,7,8]),1,'white' if g else 'cardl')
    # three robots, all at once, each with its own job
    for x in(5,30,55): bot(t,x,38,1,True)
    # the person: same one as ever, now with coffee
    X=121; t.rr(X-4,50,34,24,'suit',4); t.rect(X+22,54,7,20,'suitd'); t.rect(X+9,48,9,6,'skind')
    for i in range(7): t.rect(X+10+i//2,51+i,8-2*(i//2),1,'white')
    t.rect(X+13,54,2,8,'b2')
    t.rr(X+4,30,19,20,'skin',3); t.rect(X+19,34,4,13,'skind'); t.rect(X+3,38,2,5,'skin'); t.rect(X+22,38,2,5,'skind')
    for x,y,w,h in((X+3,25,21,8),(X+1,28,5,9),(X+20,27,5,9),(X+6,22,14,4),(X+4,32,4,3),(X+10,32,7,2)): t.rect(x,y,w,h,'hair')
    for x,y in((X+2,26),(X+8,21),(X+15,21),(X+22,24),(X+24,30),(X+5,23)): t.rect(x,y,2,2,'hair')
    t.rect(X+7,38,2,2,'ink'); t.rect(X+15,38,2,2,'ink'); t.rect(X+6,36,4,1,'hair'); t.rect(X+14,36,4,1,'hair'); t.rect(X+9,44,7,1,'hair'); t.rect(X+10,46,5,1,'skind')
    # desk
    t.rect(0,70,160,20,'wood'); t.rect(0,70,160,1,'box'); t.rect(0,80,160,1,'woodd')
    # what each robot has finished: the search, the note, the resume
    def paw(x,y): t.rect(x,y,4,4,'botl'); t.rect(x,y+3,4,1,'botd')
    t.circ(16,62,6,'ink'); t.circ(16,62,4,'sky3'); t.rect(14,59,3,1,'white'); t.line(20,66,24,70,'ink',2); paw(21,66)
    t.rect(33,59,17,11,'white'); t.rect(33,59,17,1,'cardl'); t.rect(33,69,17,1,'cardl'); t.line(33,60,41,65,'cardl'); t.line(41,65,49,60,'cardl'); t.rect(40,63,3,3,'red'); paw(31,66); paw(48,66)
    t.rect(59,54,14,17,'white'); t.rect(59,70,14,1,'cardl'); t.rect(61,56,6,2,'ink')
    for q in(60,62,64): t.rect(61,q,10,1,'cardl')
    t.line(65,67,67,69,'liq',2); t.line(67,69,71,65,'liq',2); paw(57,66); paw(72,66)
    # the button they are all waiting for, and the hand that has it
    t.rect(84,74,24,4,'grey'); t.rect(84,78,24,1,'ink'); t.rr(87,68,18,6,'red',1); t.rect(89,68,14,1,'pink'); t.rect(83,81,26,8,'white'); t.text(88,83,'SEND','redd')
    t.line(X-2,58,X-9,63,'suit',5); t.line(X-9,63,X-15,62,'skin',3); t.rect(X-18,61,4,2,'skin'); t.rect(X-18,63,2,3,'skin')
    # coffee
    t.rr(X+20,65,9,9,'white',1); t.rect(X+28,67,3,1,'white'); t.rect(X+30,67,1,4,'white'); t.rect(X+28,70,2,1,'white'); t.rect(X+21,66,7,1,'woodd'); t.rect(X+20,73,9,1,'cardl')
    for x,y in((X+23,61),(X+22,59),(X+26,62),(X+27,60)): t.rect(x,y,1,2,'botl')
    return t
# ---------------------------------------------------------------- small robot used in post art
def bot(t,x,y,look=1,smile=False):
    t.rect(x+9,y-4,1,4,'botd'); t.rect(x+8,y-6,3,2,'red'); t.rr(x,y,20,15,'bot',1); t.rect(x+16,y+1,4,13,'botd'); t.rect(x+1,y,16,1,'botl'); t.rr(x+2,y+3,14,8,'scr',1)
    for ex in(x+4,x+10): t.rect(ex,y+5,3,4,'white'); t.rect(ex+(2 if look>0 else 0),y+6,1,2,'ink')
    if smile: t.rect(x+6,y+12,7,1,'ink'); t.px(x+5,y+11,'ink'); t.px(x+13,y+11,'ink')
    else: t.rect(x+6,y+12,6,1,'ink')
    t.rect(x+7,y+15,6,2,'botd'); t.rr(x+1,y+17,18,16,'bot',1); t.rect(x+15,y+18,4,14,'botd'); t.rect(x+4,y+20,8,5,'botl'); t.rect(x+5,y+21,2,2,'liq')
def camera():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,76,'walld')
    t.rect(0,76,160,14,'b0'); t.rect(0,76,160,1,'b0d'); t.rect(0,74,160,2,'walld')
    # what the camera sees
    for y in range(26,76):
        a=126-(y-22)*1.02; b=133-(y-22)*.18; t.dith(a,y,b-a,1,'beam',.5 if y%2 else .25)
    # the benchmark: a photograph on the wall
    X,Y=14,9; t.rect(X+2,Y+2,47,57,'walld'); t.rect(X,Y,47,57,'white'); t.rect(X+4,Y+4,39,40,'sky1'); t.rect(X+4,Y+36,39,8,'park'); t.rect(X+20,Y-2,7,4,'gold')
    bot(t,X+13,Y+12,1,True); t.rect(X+4,Y+44,39,13,'white'); t.rect(X+8,Y+49,20,2,'cardl'); 
    for i,(dx,dy) in enumerate([(0,2),(1,3),(2,4),(3,3),(4,2),(5,1),(6,0)]): t.rect(X+33+dx,Y+47+dy,1,2,'liq')
    # the live agent, leaving with something
    bx,by=90,36; bot(t,bx,by,-1); t.rect(bx+3,by+33,4,5,'botd'); t.rect(bx+12,by+33,4,5,'botd'); t.rect(bx+1,by+38,6,2,'ink'); t.rect(bx+10,by+38,6,2,'ink')
    t.rect(bx-4,by+19,5,3,'botd'); t.rr(bx-17,by+17,14,11,'gold',1); t.rect(bx-17,by+17,6,1,'goldl'); t.rect(bx-15,by+15,6,2,'gold'); t.rect(bx-14,by+21,8,1,'goldd'); t.rect(bx-14,by+24,6,1,'goldd')
    # the camera
    t.rect(146,4,3,12,'grey'); t.rect(140,3,14,2,'b2'); t.rr(127,12,26,11,'white',1); t.rect(127,20,26,3,'cloudsh'); t.rect(127,12,26,1,'botl'); t.rr(122,13,6,10,'ink',1); t.rect(123,16,2,4,'panel'); t.rect(147,15,2,2,'red')
    return t
def orbit():
    t=Canvas(bg='scr'); r=random.Random(4)
    for _ in range(85): t.px(r.randrange(160),r.randrange(70),r.choice(['white','cardl','grey']))
    # sunlight that does not clock out
    t.circ(142,12,11,'goldl'); t.circ(142,12,8,'sun')
    for a in range(0,360,30):
        x=142+math.cos(math.radians(a))*16; y=12+math.sin(math.radians(a))*16; t.rect(x,y,2,2,'gold')
    # earth
    cx,cy,R=70,250,190
    for y in range(58,90):
        for x in range(160):
            d=((x-cx)**2+(y-cy)**2)**.5
            if d<=R+3: t.px(x,y,'sky0' if d>R+1 else 'sky2' if d>R else 'riv0' if d>R-6 else 'riv1')
    for x,y,w in((20,72,22),(16,74,34),(12,76,42),(10,78,40),(14,80,34),(18,82,24),(22,84,18),(96,71,18),(92,73,30),(90,75,36),(94,77,34),(98,79,30),(104,81,24),(110,83,16)): t.rect(x,y,w,2,'park'); t.rect(x+w-5,y,5,2,'parkd')
    for x,y,w in((44,68,20),(40,69,30),(60,80,24),(56,81,34),(118,74,20),(0,78,12)): t.rect(x,y,w,1,'cloud')
    def dc(x,y,s=1):
        for sx in(-1,1):
            for k in range(3):
                X=x+(13 if sx>0 else -11)+sx*k*9; t.rect(X,y+4,8,14,'panel'); t.rect(X,y+4,8,1,'rivh'); t.rect(X,y+11,8,1,'rivh'); t.rect(X+4,y+4,1,14,'rivh')
        t.rect(x-4,y+10,2,2,'grey'); t.rect(x+11,y+10,2,2,'grey')
        t.rect(x-2,y,13,22,'b2d'); t.rect(x-2,y,13,1,'grey'); t.rect(x-1,y+1,11,20,'ink')
        for j in range(5): t.rect(x,y+2+j*4,9,3,'b2'); t.rect(x+1,y+3+j*4,1,1,'liq'); t.rect(x+3,y+3+j*4,1,1,'gold' if j%2 else 'liq'); t.rect(x+5,y+3+j*4,3,1,'grey')
    dc(38,14); dc(104,34)
    for i in range(0,60,3): t.px(50+i*.73,26+i*.33,'red') if 50+i*.73<76 else None
    return t

# ---------------------------------------------------------------- ericsson: a tailor for server racks
def ericsson():
    t=Canvas(); t.sky([(0,'sky1'),(20,'sky2'),(40,'sky3'),(56,'sky4')],70); t.stars(30,24); t.cloud(98,12); t.cloud(2,20)
    for x in range(160): h=64-int(3*np.sin(x/17+2)+2*np.sin(x/8)); t.rect(x,h,1,14,'hillfar')
    t.rect(0,74,160,16,'b0'); t.rect(0,74,160,1,'b0d'); t.rect(0,75,160,1,'botl')
    for x in range(-6,160,26): t.line(x+8,90,x+18,76,'b0d')
    # cell tower
    X=145
    for y in range(12,74):
        w=1+(y-12)*.13; k='red' if ((y-12)//9)%2==0 else 'white'; t.px(X-w,y,k); t.px(X+w,y,k)
        if y%6==0: t.line(X-w,y,X+w,y+5,'cardl')
    t.rect(X-3,13,2,7,'grey'); t.rect(X+2,13,2,7,'grey'); t.rect(X,6,1,7,'grey'); t.px(X,5,'red')
    for r in (7,11,15):
        for a in range(-40,41,4):
            for sx in (-1,1): t.px(X+sx*r*math.cos(math.radians(a)),9+r*math.sin(math.radians(a)),'gold')
    # the range, S to XL
    def rack(x,w,h,tag):
        y=74-h; t.rect(x,y,w,h,'b2d'); t.rect(x,y,w,1,'b1'); t.rect(x+w-2,y,2,h,'ink'); t.rect(x+1,y+2,w-4,h-3,'ink')
        for j,yy in enumerate(range(y+3,72,5)):
            t.rect(x+2,yy,w-6,4,'b2'); t.px(x+3,yy+1,'liq'); t.px(x+5,yy+1,'gold' if (j*7+w)%3==0 else 'liq'); t.rect(x+3,yy+2,w-8,1,'b1d')
        n=width5(tag)+4; cx=x+w//2; t.rect(cx-n//2,y-11,n,9,'white'); t.rect(cx-n//2,y-3,n,1,'cardl'); t.px(cx,y-2,'cardl'); t.px(cx,y-1,'cardl'); t.text5(cx-n//2+2,y-9,tag,'ink')
    rack(8,13,18,'S'); rack(26,15,27,'M'); rack(47,18,38,'L'); rack(106,24,56,'XL')
    # the tailor
    bx,by=76,32; bot(t,bx,by,1,True); t.rect(bx+3,by+33,4,7,'botd'); t.rect(bx+12,by+33,4,7,'botd'); t.rect(bx+1,by+40,6,2,'ink'); t.rect(bx+10,by+40,6,2,'ink')
    t.rect(bx+4,by+16,2,15,'goldl'); t.rect(bx+13,by+16,2,12,'goldl')                      # tape round the neck
    for i in range(17,31,3): t.px(bx+4,by+i,'ink')
    t.rect(bx+18,by+19,9,4,'bot'); t.rect(bx+26,by+18,4,5,'botl')                          # arm holding the tape to the rack
    t.rect(102,18,4,56,'goldl'); t.rect(105,18,1,56,'gold')
    for i,y in enumerate(range(20,74,3)): t.rect(102,y,3 if i%4==0 else 2,1,'ink')
    return t
# ---------------------------------------------------------------- samsung: thirteen coupons and a friend
def samsung():
    t=Canvas(bg='wall')
    for y in range(0,90,1): t.dith(0,y,160,1,'walld',max(0,(y-20)/90))
    t.rect(0,72,160,18,'wood'); t.rect(0,72,160,1,'box'); t.rect(0,81,160,1,'woodd')
    for x,y in ((20,76),(64,85),(118,78),(140,86)): t.rect(x,y,14,1,'woodd')
    # lecture notes, abandoned
    t.rect(8,74,34,10,'white'); t.rect(8,83,34,1,'cardl')
    for y in (76,78,80): t.rect(11,y,26 if y!=80 else 11,1,'cardl')
    t.line(32,82,46,75,'gold',2); t.px(46,75,'ink')
    # phone
    X,Y=62,22; t.rr(X,Y,36,60,'ink',3); t.rr(X+2,Y+4,32,51,'scr',2); t.rect(X+13,Y+1,10,1,'grey'); t.rect(X+34,Y+6,2,48,'suitd')
    t.text(X+7,Y+8,'14 NEW','cardl')
    for i,y in enumerate((Y+16,Y+26,Y+44)):
        t.rr(X+4,y,28,8,'scr2',1); t.rect(X+6,y+2,4,4,'gold' if i!=1 else 'red'); t.rect(X+12,y+2,14,1,'grey'); t.rect(X+12,y+5,9,1,'grey')
    t.rr(X+4,Y+35,28,8,'white',1); t.circ(X+8,Y+38,2,'liq'); t.rect(X+13,Y+37,12,1,'ink'); t.rect(X+13,Y+40,15,1,'cardl')
    for sx,x in ((-1,X-3),(1,X+38)):                                                       # buzzing
        for r in (0,4): t.line(x+sx*r,Y+24-r//2,x+sx*(r+2),Y+27,'gold'); t.line(x+sx*(r+2),Y+27,x+sx*r,Y+30+r//2,'gold')
    # coupons
    def coupon(x,y,s,k):
        w=len(s)*4+7; t.rect(x+1,y+1,w,11,'b0'); t.rect(x,y,w,11,k); t.rect(x,y,w,1,'goldl' if k=='gold' else 'pink'); t.rect(x,y+4,1,3,'wall'); t.rect(x+w-1,y+4,1,3,'wall')
        for yy in range(y+2,y+10,2): t.px(x+3,yy,'white')
        t.text(x+5,y+3,s,'white')
    for x,y,s,k in ((6,8,'50%','red'),(30,2,'SALE','gold'),(102,4,'2 FOR 1','red'),(136,18,'DEAL','gold'),(4,30,'FREE!','gold'),(33,20,'-20%','red'),(107,24,'SALE','red'),(129,40,'50%','red'),(12,50,'PROMO','red'),(104,45,'FREE','gold'),(38,42,'-5%','gold'),(130,58,'1 DAY','gold'),(43,57,'2X','red')): coupon(x,y,s,k)
    # the friend
    t.rr(70,2,24,14,'white',2); t.rect(80,16,4,2,'white'); t.rect(81,18,2,1,'white'); t.rect(70+3,15,18,1,'cardl')
    for dx,r in enumerate(('01100110','11111111','11111111','01111110','00111100','00011000')):
        for i,v in enumerate(r):
            if v=='1': t.px(78+i,5+dx,'red')
    return t
# ---------------------------------------------------------------- exoplanet: the dip
def exoplanet():
    t=Canvas(bg='scr'); r=random.Random(9)
    cx,cy=80,30
    for _ in range(80):
        x,y,k=r.randrange(160),r.randrange(60),r.choice(['white','cardl','grey','grey'])
        if (x-cx)**2+(y-cy)**2>33**2: t.px(x,y,k)
    for q,f in ((31,.12),(28,.25),(25,.5)):
        for y in range(cy-q,cy+q+1):
            for x in range(cx-q,cx+q+1):
                if (x-cx)**2+(y-cy)**2<=q*q and B4[y%4][x%4]/16<f: t.px(x,y,'goldd')
    t.circ(cx,cy,22,'gold')
    for y in range(-22,23):
        for x in range(-22,23):
            if x*x+y*y<=21*21 and x+y<8: t.px(cx+x,cy+y,'goldl')
    for x,y,w in ((66,20,7),(68,22,4),(84,38,8),(88,36,4),(74,42,6),(90,18,4)): t.rect(x,y,w,1,'gold')
    px,py=127,33                                                          # the planet has just finished crossing
    for x in range(8,152,6):
        if abs(x-px)>10: t.rect(x,py,2,1,'goldd' if (x-cx)**2+(py-cy)**2<23*23 else 'cardl')
    t.circ(px,py,6,'panel')
    for y in range(-6,7):
        for x in range(-6,7):
            if x*x+y*y<=36 and x+y<-2: t.px(px+x,py+y,'bot')
    t.rect(px-3,py-1,5,1,'white'); t.rect(px,py+2,4,1,'bot')
    # the light curve, drawn as far as the planet has got
    t.rect(0,62,160,28,'scr2'); t.rect(0,62,160,1,'b2d')
    for x in range(6,px+1,3):
        d=abs(x-cx); depth=9 if d<19 else max(0,9-(d-19)*1.5) if d<26 else 0; y=69+depth+r.choice([-1,0,0,0,1]); t.rect(x,y,2,2,'liq' if depth<3 else 'goldl')
    t.rect(px-1,68,4,4,'white')
    # the telescope
    kx,ky=20,12; t.rect(kx-13,ky+1,10,8,'panel'); t.rect(kx+13,ky+1,10,8,'panel')
    for x in (kx-10,kx-7,kx+16,kx+19): t.rect(x,ky+1,1,8,'rivh')
    t.rect(kx-3,ky-2,16,13,'botl'); t.rect(kx-3,ky+7,16,4,'botd'); t.rect(kx-3,ky-2,3,13,'grey'); t.rect(kx+13,ky,2,9,'ink'); t.rect(kx+3,ky+1,5,4,'gold')
    return t
# ---------------------------------------------------------------- trip master: the camera argues with your budget
def trip():
    t=Canvas()
    def beach(x0,y0,x1,y1,sky):
        for y in range(y0,y1):
            f=(y-y0)/(y1-y0)
            for x in range(x0,x1):
                k=sky[0] if y<18 else sky[1] if y<32 else sky[2]
                if 17<=y<21 and B4[y%4][x%4]/16<(y-17)/4: k=sky[1]
                if 31<=y<35 and B4[y%4][x%4]/16<(y-31)/4: k=sky[2]
                if y>=42: k='riv0' if y<47 else 'rivh' if y<49 else 'sky2'
                shore=54+int(2.5*np.sin(x/13)+1.5*np.sin(x/5))
                if y>=shore: k='white' if y<shore+2 else 'sand'
                if y>shore+3 and (x*7+y*13)%29==0: k='sandd'
                t.px(x,y,k)
    beach(0,0,160,90,('sky1','sky2','sky3')); t.stars(20,16)
    t.circ(126,26,7,'goldl'); t.cloud(4,12); t.cloud(60,5)
    for x,w in ((0,30),(24,22)): t.rect(x,42-w//7,w,w//7+1,'hillmid')
    def palm(x,y,h,l):
        for i in range(h): t.rect(x+int(l*(i/h)**2),y-i,3,1,'rail' if i%4 else 'woodd')
        cx,cy=x+l+1,y-h
        for a,n in ((-165,17),(-140,14),(-95,9),(-45,14),(-15,17),(12,14),(170,13)):
            for i in range(n):
                X=cx+i*math.cos(math.radians(a)); Y=cy+i*math.sin(math.radians(a))*.8+(i/6.5)**2; t.rect(X,Y,2,2,'leaf' if i%3 else 'leafd')
        t.rect(cx-1,cy+1,2,2,'woodd'); t.rect(cx+2,cy+2,2,2,'woodd')
    palm(14,74,40,6); palm(146,70,34,-5)
    # shack
    def shack(x,y):
        t.rect(x,y,24,14,'wood'); t.rect(x+18,y,6,14,'woodd'); t.rect(x+3,y+3,9,6,'scr'); t.rect(x+3,y+8,9,1,'sand')
        for i in range(6): t.rect(x-3+i,y-1-i,30-2*i,1,'red' if (i%2) else 'white')
    shack(64,50)
    t.line(97,66,106,66,'red',3); t.rect(95,63,2,4,'red'); t.circ(96,69,2,'ink'); t.circ(107,69,2,'ink'); t.line(106,66,107,59,'grey'); t.rect(104,59,4,1,'ink'); t.rect(94,61,7,2,'ink')   # scooter
    # the phone, with the same beach and what it costs
    X,Y,W,H=40,26,84,50; keep=t.a[Y+4:Y+H-4,X+7:X+W-7].copy()
    t.rr(X,Y,W,H,'ink',3); t.a[Y+4:Y+H-4,X+7:X+W-7]=keep; t.rect(X+3,Y+H//2-3,1,7,'grey'); t.circ(X+W-4,Y+H//2,1,'grey')
    def pin(x,y,s):
        w=len(s)*4+9; t.rr(x,y,w,9,'white',1); t.rect(x+w//2-1,y+9,3,1,'white'); t.rect(x+w//2,y+10,1,2,'white')
        for j,r_ in enumerate(('1111','0011','1111','0110','0011')):
            for i,v in enumerate(r_):
                if v=='1': t.px(x+2+i,y+2+j,'redd')
        t.text(x+7,y+2,s,'ink')
    pin(65,33,'350'); pin(91,45,'400'); pin(48,52,'0'); 
    t.rect(52,64,7,2,'gold'); t.rect(52,63,7,1,'goldl'); t.rect(53,66,1,2,'rail'); t.rect(57,66,1,2,'rail')
    # hands
    for x,sx in ((35,1),(121,-1)):
        t.rr(x-2 if sx>0 else x-3,58,11,34,'skin',3)
        for i in range(3): t.rr(x+(4 if sx>0 else -3),55+i*6,8 if sx>0 else 6,5,'skin',1); t.rect(x+(4 if sx>0 else -3),59+i*6,8 if sx>0 else 6,1,'skind')
        t.rect(x-2 if sx>0 else x+5,62,2,28,'skind')
    return t

# ================================================================ spare scenes, for posts that have no picture of their own yet
# ---------------------------------------------------------------- notes: the robot writes things down, somebody watches
def notes():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,66,'walld')
    # window, bridge, visitor
    X,Y=102,8; t.rect(X-3,Y-3,50,46,'white'); t.rect(X,Y,44,40,'sky1'); t.rect(X,Y+16,44,10,'sky2'); t.rect(X,Y+24,44,16,'sky3'); t.cloud(X+6,Y+5)
    for x in range(44): t.px(X+x,Y+33-int(16*(1-((x-22)/22)**2)),'gold'); t.px(X+x,Y+34-int(16*(1-((x-22)/22)**2)),'goldd')
    for x in range(2,44,4): y=Y+34-int(16*(1-((x-22)/22)**2)); t.rect(X+x,y,1,Y+34-y,'gold')
    t.rect(X,Y+34,44,2,'gold'); t.rect(X,Y+36,44,4,'riv0')
    from robot import KEY,HEADS,bend,rings
    t.rect(X+27,Y+36,12,1,'swand'); t.rect(X+25,Y+37,17,1,'swanl'); t.rect(X+24,Y+38,19,2,'swan')
    rings(t,[X+k for k in (24,24,24,24,24,23,23,22,22,21,21,20,20,19,19,19,19,19,19,19,19,19)],Y+18); bend(t,X+22,Y+13); t.sprite(X+10,Y+11,HEADS['shut'],KEY)
    t.rect(X-4,Y+40,52,3,'cloudsh'); t.rect(X-4,Y+40,52,1,'white')
    # what it has learned so far
    for i,(x,y) in enumerate(((52,8),(66,11),(80,7))):
        t.rect(x+1,y+1,11,11,'walld'); t.rect(x,y,11,11,'goldl'); t.rect(x+2,y+3,7,1,'goldd'); t.rect(x+2,y+5,5+i%2*2,1,'goldd'); t.rect(x+2,y+7,6,1,'goldd'); t.px(x+5,y,'red')
    # lamp light, then the desk
    for y in range(35,66): half=5+(y-35)*.62; t.dith(38-half,y,2*half,1,'beam',.55 if y%2 else .3)
    t.rect(0,66,160,24,'wood'); t.rect(0,66,160,1,'box'); t.rect(0,77,160,1,'woodd')
    t.line(15,63,22,40,'b2',2); t.line(22,40,34,29,'b2',2); t.rr(8,63,16,3,'b2d',1); t.circ(22,40,1,'b1')
    for i in range(7): t.rect(35-i//2-1,27+i,8+i,1,'red' if i else 'redd')
    t.rect(34,34,9,1,'beam')
    # robot
    bx,by=66,34; bot(t,bx,by,-1); t.rect(bx-8,by+22,11,4,'bot'); t.rect(bx-8,by+25,11,1,'botd'); t.rect(bx-11,by+21,4,5,'botl'); t.line(bx-10,by+20,bx-14,by+27,'gold'); t.px(bx-14,by+28,'ink')
    t.rect(bx-2,66,24,1,'box')
    # its notebook
    t.rect(24,61,33,9,'red'); t.rect(25,60,15,9,'white'); t.rect(41,60,15,9,'white'); t.rect(40,60,1,9,'cardl')
    for x in (27,43):
        for j,y in enumerate((62,64,66)):
            if x==43 and j==2: continue
            t.px(x,y,'red'); t.rect(x+2,y,(9,7,8)[j],1,'cardl')
    # coffee
    t.rr(98,60,9,9,'white',1); t.rect(106,62,3,1,'white'); t.rect(108,62,1,4,'white'); t.rect(106,65,3,1,'white'); t.rect(99,61,7,1,'wood'); t.rect(98,67,9,1,'cardl')
    for x,y in ((101,57),(102,55),(101,53),(104,56),(105,54)): t.px(x,y,'cardl')
    return t
# ---------------------------------------------------------------- vent: everything is fine
def vent():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,14,1,62,'walld')
    t.rect(0,76,160,14,'b0'); t.rect(0,76,160,1,'b0d'); t.rect(0,0,160,14,'b0'); t.rect(0,13,160,1,'b0d')
    for x in range(12,160,40): t.rect(x,5,20,3,'cloud'); t.rect(x,8,20,1,'b0d')
    def rack(x,w,h):
        y=76-h; t.rect(x,y,w,h,'b2d'); t.rect(x,y,w,1,'b1'); t.rect(x+w-2,y,2,h,'ink'); t.rect(x+1,y+2,w-4,h-3,'ink')
        for j,yy in enumerate(range(y+3,74,5)):
            t.rect(x+2,yy,w-6,4,'b2'); t.px(x+3,yy+1,'liq'); t.px(x+5,yy+1,'gold' if (j*7+x)%3==0 else 'liq'); t.rect(x+3,yy+2,w-8,1,'b1d')
    for x in (66,132): rack(x,22,46)
    rack(90,40,22)
    # the hole in the ceiling, its cover, and a long steel neck with somebody's plug
    t.rect(96,0,28,14,'ink'); t.rect(95,0,1,14,'grey'); t.rect(124,0,1,14,'grey'); t.line(125,13,133,25,'grey',2)
    for i in range(1,5): t.line(125+i*2,12+i*3,129+i*2,10+i*3,'cardl')
    from robot import KEY,HEADS,bend,rings
    rings(t,[110]*7+[111]*8+[110]*4+[109]*3+[108]*3,0); bend(t,106,25,low=True)
    t.line(94,34,92,41,'redd'); t.line(92,41,95,47,'redd'); t.line(95,47,95,54,'redd'); t.rect(93,31,3,3,'ink'); t.px(93,30,'grey'); t.px(95,30,'grey')
    t.sprite(93,22,HEADS['shut'],KEY)
    # the robot on duty
    bx,by=26,37; bot(t,bx,by,-1,True); t.rect(bx+3,by+33,4,6,'botd'); t.rect(bx+12,by+33,4,6,'botd'); t.rect(bx+1,by+38,6,2,'ink'); t.rect(bx+10,by+38,6,2,'ink')
    t.rect(bx-4,by+20,6,3,'bot'); t.rect(bx-13,by+14,11,14,'wood'); t.rect(bx-12,by+16,9,11,'white'); t.rect(bx-9,by+13,3,2,'grey')
    for y in (18,21,24): t.px(bx-11,by+y,'liq'); t.rect(bx-9,by+y,5,1,'cardl')
    t.rr(7,17,49,11,'white',1); t.rect(8,28,47,1,'cardl'); t.rect(30,28,4,1,'white'); t.rect(31,29,2,1,'white'); t.text5(11,20,'ALL CLEAR','ink')
    return t
# ---------------------------------------------------------------- bill: somebody adds a line to it
def bill():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,70,'walld')
    # shelf with the robot's notebooks
    t.rect(112,20,40,2,'wood'); t.rect(112,22,40,1,'woodd')
    for x,h,k in ((115,12,'red'),(119,12,'redd'),(123,11,'b1'),(127,12,'red'),(134,10,'copper')): t.rect(x,20-h,3,h,k); t.rect(x,20-h+2,3,1,'white')
    t.rr(141,13,7,7,'white',1); t.rect(142,14,5,1,'woodd')
    # desk
    t.rect(0,70,160,20,'wood'); t.rect(0,70,160,1,'box'); t.rect(0,80,160,1,'woodd')
    # the robot, not falling for it
    X,Y=88,20; t.rect(X+15,Y-6,2,6,'botd'); t.rect(X+14,Y-9,4,3,'red')
    t.rr(X,Y,33,24,'bot',2); t.rect(X+28,Y+2,5,20,'botd'); t.rect(X+2,Y,29,1,'botl'); t.rect(X+33,Y+8,2,7,'botd')
    t.rr(X+3,Y+4,23,13,'scr',1)
    for ex in (X+6,X+16): t.rect(ex,Y+9,5,5,'white'); t.rect(ex,Y+10,2,3,'ink'); t.rect(ex-1,Y+8,7,1,'scr')
    t.rect(X+10,Y+20,8,1,'ink'); t.rect(X+11,Y+24,10,2,'botd')
    t.rr(X+2,Y+26,29,26,'bot',2); t.rect(X+26,Y+28,5,22,'botd'); t.rect(X+4,Y+26,25,1,'botl'); t.rr(X+13,Y+31,11,8,'botl',1); t.rect(X+15,Y+33,2,2,'liq'); t.rect(X+18,Y+33,5,1,'botd'); t.rect(X+18,Y+35,4,1,'botd')
    t.rect(X,70,36,1,'box'); t.rect(X,71,36,3,'wood')
    # the bill, held up
    t.rect(51,12,40,59,'walld'); t.rect(49,10,40,59,'white'); t.rect(49,68,40,1,'cardl'); t.rect(88,10,1,59,'cardl')
    for x in range(49,89,4): t.px(x,68,'wall'); t.px(x+1,68,'wall')
    t.text5(54,15,'BILL','ink'); t.rect(54,23,30,1,'cardl')
    for y in (27,31): t.rect(54,y,12 if y==27 else 15,1,'cardl'); t.rect(79,y,5,1,'cardl')
    for y in (59,63): t.rect(54,y,(20,13)[y>60],1,'cardl')
    # its hands
    t.line(X+4,Y+31,X-1,Y+27,'bot',4); t.rr(83,43,8,7,'botl',1); t.rect(83,49,7,1,'botd')
    # its notebook, open at a fresh page
    t.rect(121,66,33,9,'red'); t.rect(122,65,15,9,'white'); t.rect(138,65,15,9,'white'); t.rect(137,65,1,9,'cardl')
    for j,y in enumerate((67,69,71)): t.px(124,y,'red'); t.rect(126,y,(9,7,8)[j],1,'cardl')
    t.px(140,67,'red'); t.line(142,69,149,62,'gold'); t.px(141,70,'ink')
    # and the note that was not there a minute ago
    t.rect(45,37,31,17,'walld'); t.rect(44,36,31,17,'gold'); t.rect(44,36,31,1,'goldl'); t.rect(44,52,31,1,'goldd'); t.text(48,39,'PAY ME','ink'); t.rect(48,46,19,1,'goldd'); t.rect(48,49,14,1,'goldd')
    from robot import KEY,HEADS,bend,rings
    c=Canvas(40,40,CLEAR); rings(c,[14,14,14,14,14,13,13,12,12,11,11,10,10,9,9,9,9,9,9,9,10,10,11,11,12,13,14,15,16,17,18],7); bend(c,12,2); c.sprite(0,0,HEADS['shut'],KEY)
    for y in range(38):                                                   # drawn looking left, turned around here
        for x in range(40):
            if c.a[y,x]!=NONE: t.a[32+y,46-x]=c.a[y,x]
    return t
# ---------------------------------------------------------------- gaps: painting in what the sensors missed
def gaps():
    t=Canvas(); t.sky([(0,'sky0'),(18,'sky1'),(36,'sky2'),(50,'sky3')],70); t.stars(30,20); t.cloud(116,5); t.cloud(4,6)
    def peak(cx,top,slope,k,snow):
        for y in range(top,64):
            w=(y-top)*slope; t.rect(cx-w,y,2*w+1,1,k); t.rect(cx+w*.25,y,w*.75+1,1,k if k!='b0' else 'b0d')
            if y<top+snow: t.rect(cx-w,y,2*w+1,1,'white'); t.rect(cx+w*.3,y,w*.7+1,1,'cloudsh')
            elif y<top+snow+4:
                for x in range(int(cx-w),int(cx+w)+1):
                    if (x*7//3)%5<4-(y-top-snow): t.px(x,y,'white' if x<cx+w*.3 else 'cloudsh')
    peak(26,34,1.5,'b0',6); peak(138,30,1.45,'b0',8); peak(84,40,1.7,'b0',5)
    for x in range(160): h=62-int(3*np.sin(x/17)+2*np.sin(x/6+1)); t.rect(x,h,1,12,'hillmid')
    t.rect(0,66,160,24,'park'); t.rect(0,66,160,1,'hilll')
    for x,y in ((6,63),(13,65),(20,62),(146,64),(153,61),(139,66),(52,63),(46,65)):
        for i in range(5): t.rect(x-i//2-(i>2),y-8+i*2,1+2*(i//2+(i>2)),2,'hilld' if i%2 else 'hill')
    for y in range(66,90):                                                # the river, coming down from the mountains
        f=(y-66)/24; c=74-26*f+7*np.sin(y/4.2); w=5+34*f; t.rect(c-w/2,y,w,1,'riv0' if y%5 else 'riv1')
        if y%3==0: t.rect(c-w/2+w*((y*7)%11)/14,y,2+w*.12,1,'rivh')
    # a gauge in the water and two stations on the bank, one of them silent
    t.rect(40,64,4,18,'white')
    for y in range(65,82,4): t.rect(40,y,3,2,'red')
    for x,k in ((16,'liq'),(142,'red')): t.rect(x+3,71,1,13,'grey'); t.rr(x,66,7,6,'white',1); t.rect(x+1,71,5,1,'cardl'); t.rect(x+2,68,2,2,k); t.line(x+6,66,x+9,62,'grey')
    # the readings, and the two holes in them
    f=lambda x: 24+7*np.sin(x/13+.6)+4*np.sin(x/6.1)
    for x in range(4,160,6):
        y=int(round(f(x))); lost=28<x<54 or 96<x<128
        if not lost: t.rect(x-1,y-1,3,3,'banner')
        elif x<106: t.rect(x-1,y-1,3,3,'gold')
        else:
            for dx,dy in ((-1,-1),(1,-1),(-1,1),(1,1)): t.px(x+dx,y+dy,'banner')
    # the robot on a ladder with a brush
    X=106; bx,by=X-18,37
    for x in (bx+3,bx+17): t.line(x,by+33,x-(3 if x<bx+9 else -3),86,'box',2)
    for i,y in enumerate(range(by+37,86,6)): t.rect(bx+2-i//3,y,17+2*(i//3),1,'box'); t.rect(bx+2-i//3,y+1,17+2*(i//3),1,'boxd')
    t.rect(bx+3,by+33,4,3,'botd'); t.rect(bx+12,by+33,4,3,'botd'); t.rect(bx+2,by+35,6,2,'ink'); t.rect(bx+11,by+35,6,2,'ink'); bot(t,bx,by,1)
    y=int(round(f(X))); t.line(bx+17,by+20,bx+23,by+11,'bot',3); t.rect(bx+21,by+7,4,4,'botl'); t.line(bx+23,by+7,X+4,y+4,'wood',1); t.rect(X+2,y+1,3,3,'grey'); t.rect(X,y-1,3,3,'gold'); t.px(X+2,y+2,'gold')
    t.rect(bx-5,by+22,5,3,'bot'); t.rect(bx-9,by+24,7,7,'grey'); t.rect(bx-9,by+23,7,2,'gold'); t.rect(bx-9,by+30,7,1,'b2'); t.px(bx-8,by+25,'gold'); t.px(bx-8,by+26,'gold')
    return t
# ---------------------------------------------------------------- leaf: the plant is sick and the robot is looking at the ground
def leaf():
    t=Canvas(); t.sky([(0,'sky1'),(20,'sky2'),(38,'sky3'),(50,'sky4')],62); t.cloud(98,6); t.cloud(126,17); t.stars(24,18)
    for x in range(160): h=47-int(3*np.sin(x/21+2)+2*np.sin(x/9)); t.rect(x,h,1,14,'hillfar')
    for i,y in enumerate((52,55,59,64)):                                  # paddies
        t.rect(0,y,160,6,('hillmid','hilll','hill','park')[i]); t.rect(0,y,160,1,'rivh' if i else 'hilll')
    t.rect(0,69,160,21,'wood'); t.rect(0,69,160,1,'box'); r=random.Random(4)
    for _ in range(130): x,y=r.randrange(160),r.randrange(71,90); t.rect(x,y,r.choice([1,2,3]),1,r.choice(['woodd','woodd','box','boxd']))
    def blade(x0,y0,x1,y1,sag,wide,spots,k='leaf'):
        n=90
        for i in range(n+1):
            u=i/n; x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-sag*4*u*(1-u); w=max(1,wide*(1-u**2.4))
            t.rect(x-w/2,y-w/2,w,w,k); t.rect(x-w/2,y+w/2-1,w,1,'leafd')
        for i in range(n+1):
            u=i/n; x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-sag*4*u*(1-u)
            if u<.86: t.px(x,y,'hilll')
        for u,q in spots:
            x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-sag*4*u*(1-u); t.rr(x-q,y-q+1,2*q+1,2*q,'redd',1); t.rect(x-q+1,y-q+2,max(1,2*q-1),max(1,2*q-2),'box')
    blade(20,74,2,34,9,5,()); blade(25,74,44,22,12,6,((.72,1),),'leafd')
    blade(22,74,96,40,34,10,((.24,2),(.4,3),(.56,2),(.7,2),(.82,1)))
    blade(18,74,-8,52,10,6,((.5,1),))
    t.rect(16,72,12,4,'leafd'); t.dith(12,75,22,2,'woodd',.6)
    # the robot, on its knees, delighted
    bx,by=108,38; bot(t,bx,by,-1,True); t.rect(bx+2,by+33,17,4,'botd'); t.rect(bx+14,by+33,9,4,'botd'); t.rect(bx+21,by+31,3,6,'ink'); t.rect(bx+1,by+36,8,2,'ink')
    for ex in (bx+4,bx+10): t.rect(ex,by+5,3,4,'scr'); t.px(ex-1,by+7,'white'); t.px(ex,by+6,'white'); t.px(ex+1,by+5,'white'); t.px(ex+2,by+6,'white'); t.px(ex+3,by+7,'white')
    t.line(bx+3,by+21,bx-7,by+27,'bot',4); t.rect(bx-10,by+26,5,5,'botl'); t.line(bx-10,by+30,bx-16,by+34,'rail',2)
    cx,cy=bx-24,by+38; t.circ(cx,cy,10,'ink'); t.circ(cx,cy,8,'box')
    for x,y,w,k in ((-5,-3,4,'woodd'),(1,-5,3,'wood'),(-2,1,5,'boxd'),(3,3,3,'woodd'),(-6,4,3,'wood'),(-1,-1,2,'sand'),(4,-1,2,'sand'),(-3,5,4,'woodd')): t.rect(cx+x,cy+y,w,2,k)
    t.rect(cx-5,cy-6,4,1,'white'); t.rect(cx-6,cy-5,1,3,'white')
    for x,y in ((bx-2,by-9),): 
        for j,row in enumerate(('.rr.rr.','rprrrrr','rrrrrrr','.rrrrr.','..rrr..','...r...')):
            for i,ch in enumerate(row):
                if ch!='.': t.px(x+i-6,y+j,'red' if ch=='r' else 'pink')
    return t
# ---------------------------------------------------------------- shelf: reading
def shelf():
    t=Canvas(bg='wall'); r=random.Random(21)
    t.rect(0,78,160,12,'wood'); t.rect(0,78,160,1,'box'); t.rect(0,84,160,1,'woodd')
    t.rect(6,2,148,76,'woodd'); t.rect(8,4,144,72,'suitd')
    for y in (26,50,74): t.rect(6,y,148,3,'wood'); t.rect(6,y,148,1,'box')
    for top,base in ((4,26),(29,50),(53,74)):
        x=9
        while x<150:
            w=r.choice([3,3,4,4,5,6]); h=r.randrange(13,20 if base-top>21 else 19); k=r.choice(['b1','b2','b0','copper','stone','b1d','hillmid','redd','b0d'])
            if x+w>151: break
            if r.random()<.07: x+=w; continue
            t.rect(x,base-h,w,h,k); t.rect(x+w-1,base-h,1,h,'ink'); t.rect(x,base-h+3,w-1,1,'white' if r.random()<.5 else 'goldl')
            if w>4: t.rect(x+1,base-h+6,w-3,4,'white')
            x+=w
    # ladder
    for x in (92,112): t.line(x,8,x+ (6 if x>100 else -2),82,'box',1); t.line(x+1,8,x+1+(6 if x>100 else -2),82,'rail',1)
    for y in range(14,82,9): t.rect(92,y,22,2,'box'); t.rect(92,y+1,22,1,'rail')
    # robot, up there, with the one it wanted
    bx,by=93,17; t.rect(bx+3,by+33,4,6,'botd'); t.rect(bx+12,by+33,4,6,'botd'); t.rect(bx+1,by+38,6,2,'ink'); t.rect(bx+10,by+38,6,2,'ink'); bot(t,bx,by,-1,True)
    t.rect(bx-5,by+20,7,4,'bot'); t.rect(bx-6,by+20,3,4,'botl')
    t.rect(bx-20,by+13,17,13,'gold'); t.rect(bx-19,by+12,7,12,'white'); t.rect(bx-11,by+12,7,12,'white'); t.rect(bx-12,by+12,1,13,'goldd')
    for y in (14,16,18,20): t.rect(bx-18,by+y,5,1,'cardl'); t.rect(bx-10,by+y,5 if y<20 else 3,1,'cardl')
    # a pile for later
    for i,(k,w) in enumerate((('b1',26),('red',22),('stone',25),('copper',20),('white',23))): y=79-(i+1)*4+3; t.rect(20+i%2*2,y,w,4,k); t.rect(20+i%2*2,y+3,w,1,'ink'); t.rect(20+i%2*2+3,y+1,6,1,'white' if k!='white' else 'cardl')
    t.rr(52,72,9,9,'white',1); t.rect(60,74,2,1,'white'); t.rect(61,74,1,4,'white'); t.rect(60,77,2,1,'white'); t.rect(53,73,7,1,'woodd'); t.rect(52,79,9,1,'cardl')
    return t

# ---------------------------------------------------------------- portraits: everybody has one
def portraits():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,76,'walld')
    t.rect(0,76,160,14,'b0'); t.rect(0,76,160,1,'b0d'); t.rect(0,74,160,2,'walld')
    def frame(x,y,edge,back):
        t.rect(x+2,y+2,21,27,'walld'); t.rect(x,y,21,27,edge); t.rect(x+2,y+2,17,23,back)
    def face(x,y,skin,hair,cut,shirt):                        # x, y: the corner of the frame
        x+=2; y+=2
        if cut=='long': t.rr(x+3,y+4,11,14,hair,1)
        if cut=='scarf': t.rr(x+3,y+3,11,15,hair,2)
        t.rr(x+2,y+17,13,7,shirt,1); t.rect(x+2,y+22,13,1,shirt); t.rect(x+7,y+14,3,4,skin); t.rr(x+4,y+5,9,10,skin,1)
        if cut in('short','beard'): t.rect(x+4,y+4,9,3,hair); t.px(x+4,y+7,hair); t.px(x+12,y+7,hair)
        if cut=='long': t.rect(x+4,y+4,9,3,hair); t.rect(x+4,y+7,2,1,hair)
        if cut=='bun': t.rr(x+6,y+1,5,4,hair,1); t.rect(x+4,y+4,9,3,hair); t.px(x+4,y+7,hair); t.px(x+12,y+7,hair)
        if cut=='curls': t.rr(x+3,y+2,11,5,hair,1); t.rect(x+3,y+6,2,3,hair); t.rect(x+12,y+6,2,3,hair)
        if cut=='beard': t.rect(x+4,y+11,9,3,hair); t.rect(x+6,y+14,5,1,hair)
        if cut=='scarf': t.rect(x+4,y+4,9,2,hair); t.rect(x+4,y+14,9,3,hair)
        t.px(x+6,y+9,'ink'); t.px(x+10,y+9,'ink'); t.rect(x+7,y+12,3,1,'white' if cut=='beard' else 'redd')
    row=[('woodd','sky2','skin','hair','short','suit'),('gold','stone','fair','woodd','long','b1'),('ink','sky1','woodd','ink','curls','copper'),('woodd','cloudsh','fair','fairh','bun','red'),
         ('ink','stone','box','hair','beard','b2'),('gold','sky2','fair','panel','scarf','suit'),
         ('gold','sky1','box','ink','long','redd'),('ink','cloudsh','woodd','hair','bun','gold'),('woodd','sky2','fair','grey','beard','b1')]
    for i,(e,b,sk,h,c,sh) in enumerate(row):
        x,y=(5+26*i,6) if i<6 else (5+26*(i-6),41); frame(x,y,e,b); face(x,y,sk,h,c,sh)
    # the odd one out, with its own lamp
    X,Y=83,41
    t.rect(X+22,Y+2,3,27,'walld'); frame(X,Y,'gold','riv0'); t.rect(X,Y,21,1,'goldl'); t.rect(X+2,Y+2,17,7,'sky3'); t.rect(X+2,Y+9,17,1,'rivh'); t.rect(X+4,Y+13,6,1,'rivh'); t.rect(X+13,Y+16,6,1,'rivh')
    t.rr(X+4,Y+15,13,10,'sand',1); t.rect(X+4,Y+20,13,5,'sand'); t.rr(X+7,Y+6,7,8,'hair',1); t.rr(X+6,Y+12,9,9,'gold',2); t.rr(X+8,Y+14,5,5,'goldd',1); t.rect(X+8,Y+18,5,1,'red'); t.px(X+5,Y+22,'red'); t.px(X+14,Y+22,'leaf')
    t.rect(X+6,Y-5,9,2,'b2'); t.rect(X+10,Y-7,1,2,'b2'); t.rect(X+7,Y-3,7,1,'beam'); t.rect(X+5,Y-1,11,1,'beam')
    # somebody has to count them
    bx,by=124,36; bot(t,bx,by,-1); t.rect(bx+3,by+33,4,5,'botd'); t.rect(bx+12,by+33,4,5,'botd'); t.rect(bx+1,by+38,6,2,'ink'); t.rect(bx+10,by+38,6,2,'ink')
    t.rect(bx-3,by+20,5,3,'botd'); t.rect(bx-12,by+15,11,15,'wood'); t.rect(bx-11,by+17,9,12,'white'); t.rect(bx-8,by+14,4,2,'grey')
    for y in(19,23): 
        for k in range(4): t.rect(bx-10+2*k,by+y,1,3,'ink')
        t.line(bx-10,by+y+2,bx-4,by+y,'red')
    return t
# ---------------------------------------------------------------- thinking: a very short letter
def thinking():
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,66,'walld')
    # what it is thinking about
    cloud=[(27,17,9),(28,30,9),(42,11,9),(59,9,8),(76,11,9),(93,9,8),(106,16,9),(107,29,9),(92,36,8),(75,35,9),(58,37,8),(42,35,8)]
    for grow,k in ((1,'white'),(0,'scr')):
        for x,y,a in cloud: t.circ(x,y,a+grow,k)
        t.rect(27,11,80,25,k); t.circ(111,43,2+grow,k); t.rect(115-grow,48-grow,2+2*grow,2+2*grow,k)
    r=random.Random(11)
    for _ in range(40):
        x,y=r.randrange(22,113),r.randrange(6,40)
        if math.hypot((x-67)/46,(y-23)/18)<1: t.px(x,y,r.choice(['white','cardl','grey','goldl']))
    t.circ(50,23,6,'goldl'); t.circ(50,23,4,'sun')
    for a in (13,19):                                         # orbits
        for k in range(0,360,9 if a<15 else 7): t.px(50+a*1.4*math.cos(math.radians(k)),23+a*.62*math.sin(math.radians(k)),'grey')
    t.circ(64,17,2,'panel'); t.px(64,16,'sky1'); t.circ(30,29,2,'red'); t.circ(73,28,2,'liq')
    t.rect(88,11,20,1,'cardl'); t.rect(88,14,14,1,'cardl'); t.rect(88,17,17,1,'cardl'); t.rect(92,22,1,11,'cardl'); t.rect(92,32,17,1,'cardl')
    for i,h in enumerate((3,5,4,8,9)): t.rect(95+3*i,32-h,2,h,'liq' if i<4 else 'gold')
    # the clock, and how long this has been going on
    t.circ(141,16,10,'b2d'); t.circ(141,16,8,'white'); t.rect(141,10,1,7,'ink'); t.rect(141,16,5,1,'ink'); t.px(141,16,'red')
    for x,y in ((141,9),(141,23),(134,16),(148,16)): t.px(x,y,'grey')
    # desk
    t.rect(0,66,160,24,'wood'); t.rect(0,66,160,1,'box'); t.rect(0,77,160,1,'woodd')
    # the robot, chin in hand
    bx,by=119,38; bot(t,bx,by,-1); t.rect(bx-6,by+27,10,4,'bot'); t.rect(bx-6,by+30,10,1,'botd'); t.rect(bx-6,by+17,4,11,'bot'); t.rect(bx-3,by+17,1,11,'botd'); t.rect(bx-6,by+13,8,4,'botl')
    t.rect(bx-8,66,30,1,'box')
    # everything it has written so far
    t.rect(60,57,40,13,'cloudsh'); t.rect(59,55,40,14,'white'); t.text(64,58,'HI','ink'); t.px(73,62,'ink'); t.px(72,63,'ink'); t.rect(59,68,40,1,'cardl')
    t.line(80,64,90,54,'gold'); t.px(79,65,'ink'); t.px(91,53,'red')
    # cold coffee, crumpled attempts
    t.rr(36,60,9,9,'white',1); t.rect(44,62,3,1,'white'); t.rect(46,62,1,4,'white'); t.rect(44,65,3,1,'white'); t.rect(37,61,7,1,'woodd'); t.rect(36,67,9,1,'cardl')
    for x,y in ((13,65),(22,66),(18,60)): t.circ(x,y,3,'white'); t.rect(x-1,y+3,4,1,'cardl'); t.px(x-1,y-1,'cardl'); t.px(x,y,'cardl'); t.px(x+1,y-1,'cardl'); t.px(x-2,y+1,'cardl')
    return t

# ---------------------------------------------------------------- forecast: very sure, very wet
def forecast(sure=88):
    t=Canvas(bg='wall')
    for x in range(0,160,20): t.rect(x,0,1,76,'walld')
    t.rect(0,76,160,14,'b0'); t.rect(0,76,160,1,'b0d')
    # the map behind it
    t.rect(74,8,80,54,'walld'); t.rr(72,6,80,54,'ink',1); t.rect(74,8,76,50,'sky1')
    for x,y,w in ((86,14,40),(81,15,58),(78,17,64),(77,20,68),(77,24,69),(79,28,66),(79,32,63),(82,36,60),(85,40,52),(90,44,30)): t.rect(x,y,w,5,'park')
    for x,y,w in ((79,33,63),(82,37,60),(85,41,52),(90,45,30)): t.rect(x,y+3,w,1,'parkd')
    t.line(82,24,98,30,'riv0',2); t.line(98,30,112,27,'riv0',2); t.line(98,30,104,42,'riv0',2)
    def sun(x,y,r=5):
        for k in range(8): t.line(x+(r+2)*math.cos(k*math.pi/4),y+(r+2)*math.sin(k*math.pi/4),x+(r+4)*math.cos(k*math.pi/4),y+(r+4)*math.sin(k*math.pi/4),'goldl')
        t.circ(x,y,r,'gold'); t.circ(x,y,r-1,'goldl')
    sun(134,22); sun(90,20,3); sun(120,40,3)
    w=len(f'SUN {sure}%')*4+7; t.rect(108-w//2+4,48,w,11,'ink'); t.rect(107-w//2+4,47,w,11,'white'); t.text(111-w//2+4,50,f'SUN {sure}%','ink')
    # the weather in the studio
    for x,y in ((40,4),(33,8),(41,9),(50,8),(58,9)): t.circ(x,y,6,'grey')
    t.rect(27,10,38,5,'grey'); t.rect(29,14,34,2,'botd')
    for x,y in ((37,2),(47,5)): t.circ(x,y,3,'botd')
    r=random.Random(4)
    for _ in range(46):
        x,y=r.randrange(28,64),r.randrange(18,74); t.rect(x,y,1,3,'panel' if r.random()<.6 else 'star1')
    t.rr(20,79,52,6,'panel',2); t.rect(26,80,30,1,'star1'); t.rect(34,83,26,1,'b2')
    # the robot, not a doubt in its head
    bx,by=36,37; bot(t,bx,by,1,True); t.rect(bx+3,by+33,4,6,'botd'); t.rect(bx+12,by+33,4,6,'botd'); t.rect(bx+1,by+39,7,2,'ink'); t.rect(bx+10,by+39,7,2,'ink')
    t.line(bx+17,by+20,bx+25,by+14,'bot',4); t.rect(bx+24,by+12,4,4,'botl'); t.line(bx+27,by+13,bx+49,by-4,'wood',1); t.px(bx+49,by-4,'red'); t.px(bx+50,by-5,'red'); t.px(bx+49,by-5,'red')
    t.rr(bx-3,by+19,5,11,'botd',1)
    for x,y in ((bx+3,by-2),(bx+14,by-1),(bx-1,by+15),(bx+20,by+16),(bx+6,by-3)): t.rect(x,y,2,1,'star1')
    # an umbrella, where it always is
    t.line(7,55,10,72,'red',3); t.line(8,54,11,72,'redd',1); t.rect(6,50,1,6,'ink'); t.rect(4,49,3,1,'ink'); t.px(3,50,'ink'); t.px(3,51,'ink')
    t.line(15,57,12,72,'panel',2); t.rect(15,52,1,6,'wood'); t.rect(14,51,3,2,'woodd')
    t.rect(4,63,14,17,'b2'); t.rect(4,63,14,1,'b1'); t.rect(15,64,3,16,'b2d'); t.rect(4,67,14,1,'gold')
    return t

TILES={'drone':drone,'quik':quik,'jailvax':jailvax,'openrole':openrole,'ericsson':ericsson,'samsung':samsung,'exoplanet':exoplanet,'trip':trip,'camera':camera,'orbit':orbit,'notes':notes,'vent':vent,'shelf':shelf,'bill':bill,'gaps':gaps,'leaf':leaf,'portraits':portraits,'thinking':thinking,'forecast':forecast}
if __name__=='__main__':
    for k in sys.argv[1:] or TILES: TILES[k]().save(k)
