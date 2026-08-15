public class Main_b7ad4c64d61843efa10d5868dc5a90ec {
public static void main(String[] args) {
for (int i = 0; i < 1000000; i++) {
// Simulating heavy workload
if (i % 100000 == 0) System.out.println("Reached: " + i);
}
System.out.println("Large loop completed.");
}
}