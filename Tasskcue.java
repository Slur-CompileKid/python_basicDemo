import java.util.LinkedList;
import java.util.Queue;
import java.util.Scanner;
public class Tasskcue {
    
    public static void main(String[] args) {
     
        Scanner scanner = new Scanner(System.in);
        Queue<String> singerQueue = new LinkedList<>();

        // Input loop until user types 'x'
        while (true) {
            System.out.print("Enter singer name (or 'x' to stop): ");
            String name = scanner.nextLine();
            if (name.equalsIgnoreCase("x")) {
                break;
            }
            singerQueue.offer(name); 
        }

        // Display queue
        System.out.println("\n🎶 Singers in queue:");
        System.out.println(singerQueue);

        // Perform karaoke and assign random score
        while (!singerQueue.isEmpty()) {
            int min=75; int range = 25;
            int score = (int)(Math.random() * range)+min;
             String singer = singerQueue.poll(); // Dequeue
            System.out.println(singer + " performed and scored " + score + "/100!");
        }

       
    }
}

