#include<stdio.h>
#include<conio.h>
#include<graphics.h>
void main()
{
    int x1,y1,x2,y2,gd,gm,tx,ty;
    gd=DETECT;
    initgraph=(&gd,&gm,"C:\\TURBOC3\\BGI");
    printf("enter coordinate of rectangle as:x1,y1,x2,y2");
    scanf("%d%d%d%d",&x1,&y1,&x2,&y2);
    rectangle(x1,y1,x2,y2);
    printf("enter treanslation point tx,ty:");
    scanf("%d %d",&tx,&ty);
    x1=x1+tx;
    y1=y2+ty;
    x2=x2+tx;
    y2=y2+ty;
    printf("after translation");
    rectangle(x1,y1,x2,y2);
    getch();
    closegraph();
    }