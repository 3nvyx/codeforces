class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF        # thirty-two 1 bits: "& MASK" keeps a value inside 32 bits
        MAX_INT = 0x7FFFFFFF     # largest positive signed 32-bit value

        while b != 0:
            carry = (a & b) << 1         # columns where both bits are 1 carry into the next column
            a = (a ^ b) & MASK           # column-wise sum, ignoring carries
            b = carry & MASK             # the carries still have to be added: go round again

        # a is now a 32-bit pattern. If its top bit is set it stands for a negative number:
        # flip the low 32 bits, then flip everything, which fills the high bits with 1s.
        return a if a <= MAX_INT else ~(a ^ MASK)
