import java.util.Scanner;
import java.util.LinkedList;
import java.util.Queue;
public class Kantahan {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        Queue<String[]> karaoke=new LinkedList<>();

        while (true) {
            System.out.println("Enter singer name[or 'x' to finish.]");
            String name=s.nextLine();
            if(name.equalsIgnoreCase("x"))
            break;

            System.out.println("Enter song name: ");
            String song=s.nextLine();
            karaoke.offer(new String[]{name, song});
        }
        while (!karaoke.isEmpty()) {
            String []entry =karaoke.poll();
            int min=75, range=25;
            int score=(int) Math.random()*range+min;
            System.out.println(entry[0] + " " + "sings "+entry[1] +" "+ "and scores "+ score + "!");
        }
        }
    }
    

