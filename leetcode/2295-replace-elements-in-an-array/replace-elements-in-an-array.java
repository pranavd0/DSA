import java.util.HashMap;

class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        HashMap<Integer, Integer> indexMap = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            indexMap.put(nums[i], i);
        }

        for (int[] operation : operations) {
            int oldValue = operation[0];
            int newValue = operation[1];
            int index = indexMap.remove(oldValue);

            nums[index] = newValue;
            indexMap.put(newValue, index);
        }

        return nums;
    }
}
