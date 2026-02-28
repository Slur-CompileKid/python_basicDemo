import java.util.LinkedList;
import java.util.Queue;
import java.util.Scanner;
public class Karaoke {
    


    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Queue<String[]> queue = new LinkedList<>();
       

        // Input loop
        while (true) {
            System.out.print("Singer name (or 'x' to stop): ");
            String name = sc.nextLine();
            if (name.equalsIgnoreCase("x")) break;

            System.out.print("Song title: ");
            String song = sc.nextLine();

            queue.offer(new String[]{name, song});
        }

        // Perform karaoke
        while (!queue.isEmpty()) {
            String[] entry = queue.poll();
            int min=75; int range = 25;
            int score = (int)Math.random() * range + min;
            System.out.println(entry[0] + " sang '" + entry[1] + "' and scored " + score + "/100!");
        }

     
    }
}

