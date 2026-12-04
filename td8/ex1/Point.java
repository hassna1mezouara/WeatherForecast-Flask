package ex1;

public class Point extends figure {
    private int  x,y;
    public Point(int x,int y){
        this.x=x;
        this.y=y;
    }
    
    public void dessiner(){System.out.println("dessiner le point aec les coordonees"+x +"et"+y);}

    public void translate(int dx,int dy){
        x+=dx;
        y+=dy;
    }
}
