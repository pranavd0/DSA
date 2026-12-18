/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode oddEvenList(ListNode head) 
    {
        if(head==null||head.next==null||head.next.next==null)
        {
            return head;
        }

        ListNode odd = head;
        ListNode even = head.next;

        int iCnt = 3;
        ListNode temp =head.next.next;

        ListNode evenH = even;

        while(temp!=null)
        {
            if(iCnt%2!=0)
            {
                odd.next=temp;
                odd=odd.next;
            }
            else
            {
                even.next=temp;
                even=even.next;
            }
            iCnt++;
            temp=temp.next;
        }  

        odd.next=evenH;
        even.next=null;

        return head;  
    }
}
