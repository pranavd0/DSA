/*
 * Platform: GeeksforGeeks
 * Problem: Sort Llinked List of 0s, 1s and 2s
 * URL: https://www.geeksforgeeks.org/problems/given-a-linked-list-of-0s-1s-and-2s-sort-it/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Amazon, Microsoft, MakeMyTrip, NPCI, Linked List
 * Runtime: 1.85 s
 * Memory: N/A
 * Synced: 2026-12-14T07:04:29.165Z
 */

/*
class Node {
    int data;
    Node next;

    Node(int d)
    {
        data = d;
        next = null;
    }
}*/

class Solution {
    public Node segregate(Node head) {
        // code here
        Node temp = head;
        
        int zero = 0;
        int one = 0;
        int two = 0;
        
        while(temp!=null)
        {
            if(temp.data==0)
            {
                zero++;
            }
            else if(temp.data==1)
            {
                one++;
            }
            else
            {
                two++;
            }
            
            temp = temp.next;
        }
        
        temp = head;
        
        while(temp!=null)
        {
            if(zero>0)
            {
                temp.data=0;
                zero--;
            }
            else if(one > 0)
            {
                temp.data = 1;
                one--;
            }
            else
            {
                temp.data = 2;
                two--;
            }
            temp=temp.next;
        }
        
        return head;
        
        
    }
}
