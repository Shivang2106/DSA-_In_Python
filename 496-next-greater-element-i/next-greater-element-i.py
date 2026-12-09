class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        lis = []
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    found = False
                    for k in range(j + 1, len(nums2)):
                        if nums2[k] > nums1[i]:
                            lis.append(nums2[k])
                            found = True
                            break
                    if not found:
                        lis.append(-1)
                    break
        return lis