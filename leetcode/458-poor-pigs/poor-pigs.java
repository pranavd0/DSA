class Solution {
    public int poorPigs(int buckets, int minutesToDie, int minutesToTest) 
    {
        int rounds = minutesToTest/minutesToDie;
        
        int n =0;
            
        while(Math.pow(rounds+1,n)<buckets)
        {
            n++;
        }

        return n;
    }
}
