# ======================================
# LeetCode Problem: add two numbers
# Language: python3
# Link: https://leetcode.com/problems/add-two-numbers/
# Synced by: LinkCode
# Date: 19/12/2026, 12:38:10
# ======================================


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            total = carry

            if l1:
                total = total + l1.val
                l1 = l1.next

            if l2:
                total = total + l2.val
                l2 = l2.next

            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next

        return dummy.next