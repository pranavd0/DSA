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
    public ListNode removeNodes(ListNode head) 
    {
        if(head==null|head.next==null)
        {
            return head;
        }

        ListNode newH = reverse(head);

        ListNode temp = newH.next;
        ListNode prev = newH;

        while(temp!=null)
        {
            if(temp.val<prev.val)
            {
                prev.next=temp.next;
            }
            else
            {
                prev=prev.next;
            }

            temp=temp.next;
        }

        return reverse(newH);    
    }
    private ListNode reverse(ListNode temp)
    {
        ListNode curr = temp;
        ListNode Next = temp.next;
        ListNode prev = null;

        while(curr!= null)
        {
            Next = curr.next;
            curr.next=prev;
            prev=curr;
            curr=Next;
        }

        return prev;
    }
}
