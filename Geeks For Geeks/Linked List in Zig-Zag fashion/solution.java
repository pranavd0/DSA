/*
 * Platform: GeeksforGeeks
 * Problem: Linked List in Zig-Zag fashion
 * URL: https://www.geeksforgeeks.org/problems/linked-list-in-zig-zag-fashion/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Amazon, OYO Rooms, Linked List
 * Runtime: 0.13 s
 * Memory: N/A
 * Synced: 2026-12-14T20:43:11.819Z
 */

/* Structure of link list Node
class Node {
  public int data;
  public Node next;

  public Node(int x) {
      data = x;
      next = null;
  }
}*/
class Solution {
    public Node zigZag(Node head) {
        // code here
        if(head==null||head.next==null)
        {
            return head;    
        }
        
        Node curr = head;
        Node prev = null;
        Node Next = head.next;
        
        if(Next.data<curr.data)
        {
            curr.next=Next.next;
            Next.next=curr;
            prev=Next;
            head=prev;
        }
        else
        {
            prev=curr;
            curr=curr.next;
            Next=Next.next;
        }
        
        int iCnt = 2;
        
        while(curr.next!=null)
        {
            Next=curr.next;
            
            if(iCnt % 2 != 0 && Next.data<curr.data)
            {
                curr.next=Next.next;
                Next.next=curr;
                prev.next=Next;
            }
            else if(iCnt % 2 == 0 && Next.data>curr.data)
            {
                curr.next=Next.next;
                Next.next=curr;
                prev.next=Next;
            }
            else{
                curr=curr.next;
            }
            
            prev=prev.next;
            
            iCnt++;
        }
        
        return head;
    }
}
