
def fun(x1,x2,y1,y2):
    m=(y2-y1)/(x2-x1)
    x_next=x1
    y_next=y1
    if m==1:
        for i in range (max(abs(x2-x1),abs(y2-y1))):
            x_next=x_next+1
            y_next=y_next+1
            print(x_next,y_next,sep=',')
    elif m>1:
        for i in range (max(abs(x2-x1),abs(y2-y1))):
            x_next=x_next+1
            y_next=y_next+1
            print(x_next,y_next,sep=',')
            
    else:
        for i in range (max(abs(x2-x1),abs(y2-y1))):
            x_next=x_next+1
            y_next=y_next+m
            print(x_next,y_next,sep=',')
    
fun(1,7,11,17)