package ex1;
import java.util.*;

public class figureCompose extends figure {
    private List<figure>enfants =new ArrayList<>();
    public void ajouter(figure f){enfants.add(f);}
    public void supprimer (figure f){enfants.remove(f);}
    public void dessiner(){for (figure f :enfants)f.dessiner();}
    public void translate(int dx, int dy){for (figure f :enfants)f.translate(dx,dy);}
    
}
