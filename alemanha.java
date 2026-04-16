import javax.swing.*;
import java.awt.*;

public class Alemanha {

    public static void main(String[] args) {

        JFrame frame = new JFrame("Alemanha");
        frame.setSize(800, 480);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        frame.setLayout(new GridLayout(3, 1));

        JPanel preto = new JPanel();
        preto.setBackground(Color.BLACK);

        JPanel vermelho = new JPanel();
        vermelho.setBackground(new Color(221, 0, 0)); // #DD0000

        JPanel dourado = new JPanel();
        dourado.setBackground(new Color(255, 206, 0)); // #FFCE00

        frame.add(preto);
        frame.add(vermelho);
        frame.add(dourado);

        frame.setVisible(true);
    }
}
