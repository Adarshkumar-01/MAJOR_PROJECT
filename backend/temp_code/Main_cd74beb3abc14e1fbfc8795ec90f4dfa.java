public class Main_cd74beb3abc14e1fbfc8795ec90f4dfa {
    public static void main(String[] args) {
        int[] arr = {2, 4, 6, 8, 10};
        int target = 8;

        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                System.out.println("Found at index " + i);
                break;
            }
        }
    }
}