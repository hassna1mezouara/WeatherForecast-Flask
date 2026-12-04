package ex1;

public class Ligne extends figure{
    private Point p1,p2;
    public Ligne(Point p1,Point p2){
        this.p1=p1;
        this.p2=p2;
    }
    public void dessiner(){System.out.println("dessiner une Ligne");}
    public void translate(int dx,int dy){p1.translate(dx, dy);
        p2.translate(dx, dy);
    }
    
    
}
