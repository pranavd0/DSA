/*
 * Platform: GeeksforGeeks
 * Problem: Delete Nodes with Greater on Right
 * URL: https://www.geeksforgeeks.org/problems/delete-nodes-having-greater-value-on-right/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Amazon, Linked List
 * Runtime: 0.26 s
 * Memory: N/A
 * Synced: 2026-12-14T08:28:26.706Z
 */

/* Structure of linked list node
class Node {

    int data;
    Node next;

    Node(int d) {
        data = d;
        next = null;
    }
}
*/
class Solution {
    Node compute(Node head) 
    {
        if(head == null || head.next == null)
        {
            return head;
        }
        
        Node newH=reverse(head);
        Node temp=newH.next;
        Node prev=newH;
        
        while(temp!=null)
        {
            if(prev.data>temp.data)
            {
                prev.next=temp.next;
            }
            else
            {
                prev=prev.next;
            }
            
            temp=temp.next;
        }
        
        return(reverse(newH));
    }
    
    Node reverse(Node head)
    {
        Node curr=head;
        Node prev=null;
        Node Next=head;
        
        while(curr!=null)
        {
            Next=curr.next;
            curr.next=prev;
            prev=curr;
            curr=Next;
        }
        
        return prev;
    }
}
