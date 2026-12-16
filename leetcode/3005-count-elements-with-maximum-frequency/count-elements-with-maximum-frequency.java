class Solution {
    public int maxFrequencyElements(int[] nums) 
    {
        ArrayList<Integer> list = new ArrayList<>();

        HashMap<Integer, Integer> map = new HashMap<>();

        for(int i = 0; i < nums.length; i++)
        {
            map.put(nums[i], map.getOrDefault(nums[i], 0)+1);
        }

        int maxfreq = 0;
        int currmax = 0;
        for(Integer freq : map.values())
        {
            if(freq==currmax)
            {
                maxfreq+=freq;
            }
            else if(freq>currmax)
            {
                maxfreq=freq;
                currmax=freq;
            }
        }

        return maxfreq;
    }
}
