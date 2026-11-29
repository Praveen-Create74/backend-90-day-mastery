def merge(self, nums1: list[int], m: int, nums2: list[int], n: int):
        """
        Do not return anything, modify nums1 in-place instead.
        """
        l=m-1
        r=n-1
        write=m+n-1
        while l>=0 and r>=0:
            if nums1[l]>nums2[r]:
                nums1[write]=nums1[l]
                l-=1
                write-=1
            elif nums1[l]<nums2[r]:
                nums1[write]=nums2[r]
                r-=1
                write-=1
            else:
                nums1[write]=nums2[r]
                r-=1
                write-=1
        while r >= 0:
            nums1[write] = nums2[r]
            r -= 1
            write -= 1
        print(nums1)
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3
merge(None, nums1, m, nums2, n)