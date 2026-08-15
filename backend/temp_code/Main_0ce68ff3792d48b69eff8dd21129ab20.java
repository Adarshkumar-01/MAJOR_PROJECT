public class Main_0ce68ff3792d48b69eff8dd21129ab20 {
    public static void main(String[] args) {
        int[] arr = {12, 11, 13, 5, 6, 7};
        int target = 5;
        int result = linearSearch(arr, target);
        
        if (result == -1) {
            System.out.println("Element not present in array");
        } else {
            System.out.println("Element found at index: " + result);
        }
    }

    public static int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                return i;
            }
        }
        return -1;
    }
}