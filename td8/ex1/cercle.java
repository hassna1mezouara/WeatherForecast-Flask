package ex1;

public class cercle extends figure{
    private Point centre;
    private int rayon;
    public cercle(Point centre,int rayon)   {
        this.centre=centre;
        this.rayon=rayon;
    }
    public void dessiner(){System.out.println("dessiner le cerle avec le rayon :"+rayon);}
     public void translate(int dx,int dy){
        centre.translate(dx, dy);
    }
}
