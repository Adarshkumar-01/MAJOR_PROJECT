public class Main_c4867b7888a24e4aa1d719eb3c81d376 {
public static void main(String[] args) {
for (int i = 0; i < 1000000; i++) {
// Simulating heavy workload
if (i % 100000 == 0) System.out.println("Reached: " + i);
}
System.out.println("Large loop completed.");
}
}