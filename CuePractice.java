import java.util.LinkedList;
import java.util.Queue;
import java.util.Scanner;
public class CuePractice {
    
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Queue<String> queue = new LinkedList<>();

        while (true) {
            System.out.println("1. Add Singer");
            System.out.println("2. Perform");
            System.out.println("3. Exit");
            System.out.print("Choose: ");
            String choice = scanner.nextLine();

            switch (choice) {
                case "1":
                    System.out.print("Singer's name: ");
                    String name = scanner.nextLine();
                    queue.add(name);
                    break;
                case "2":
                    if (queue.isEmpty()) {
                        System.out.println("No singers in queue.\n");
                    } else {
                        String singer = queue.poll();
                        int min=1, max=100;
                        int score = (int)(Math.random() * (max - min + 1) + min);
                        System.out.println(singer + " sang and scored " + score + "/100!\n");
                    }
                    break;
                case "3":
                    System.out.println("Exiting karaoke program.");
                    return;
                default:
                    System.out.println("Invalid.\n");
            }
        }
    }
}
  