class Solution {
    public int[] twoSum(int[] nums, int target) {
        int i,j;
        for(i=0;i<nums.length;i++){
            for(j=i+1;j<nums.length;j++){
                if(nums[i]+nums[j]==target)
            {      return new int[] {i,j};
            }
        }
}
return new int[] {};}

}
class Main{
    public static void main(String[] args){
        Solution obj=new Solution();
        int[] arr={2,7,11,15};
        obj.twoSum(arr,9);
    }
}
