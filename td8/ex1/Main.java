package ex1;

public class Main {
    public static void main(String[] args) {
        figureCompose maison =new figureCompose();

        maison.ajouter(new cercle(new Point(0, 0), 10));
        maison.ajouter(new Ligne(new Point(0, 0),new Point(5, 5)));
        figureCompose dessin=new figureCompose();
        dessin.ajouter(maison);
        dessin.ajouter(new Point(100, 100));
        dessin.dessiner();
        dessin.translate(10, 10);
        System.err.println("apres la translation");
        dessin.dessiner();
    }
}
