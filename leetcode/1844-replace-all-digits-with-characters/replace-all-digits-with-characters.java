class Solution {
    public String replaceDigits(String s) 
    {
        StringBuilder ans = new StringBuilder("");

        for(int i = 0; i < s.length(); i++)
        {
            if(i % 2 != 0)
            {
                char c = s.charAt(i-1);
                char a = (char)(c + (s.charAt(i) - '0'));
                ans.append(a);
            }
            else
            {
                ans.append(s.charAt(i));
            }
        }

        return ans.toString();

    }
}
